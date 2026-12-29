"""Browser regression tests for the JavaScript challenge runner.

From the repository root, run
    python -m pip install pytest playwright
    python -m playwright install chromium
    python -m pytest -q tests/test_devarena.py
"""

import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    # Use an isolated origin and storage for each test. No development server required.
    app = Path(__file__).resolve().parents[1] / "index.html"
    page = browser.new_page(viewport={"width": 1150, "height": 850})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://app.test/", lambda route: route.fulfill(path=app))
    page.goto("https://app.test/")
    yield page
    page.close()
    assert not errors, errors


def test_drafts_and_successful_run(page):
    p = page
    solution = 'function solve(input) {return [...input].reverse().join("")}'
    p.fill("#code", solution)
    p.select_option("#challenge", "1")
    assert "Write your solution" in p.input_value("#code")
    p.fill("#code", "")
    p.select_option("#challenge", "0")
    assert p.input_value("#code") == solution
    assert p.evaluate("""() => {document.querySelector('#run').click();
        return document.querySelector('#code').readOnly && document.querySelector('#run').disabled}""")
    p.wait_for_function(
        "document.querySelector('#out').textContent.length>0", timeout=6500
    )
    assert p.inner_text("#out").count("PASS") == 3, p.inner_text("#out")
    assert p.is_editable("#code")
    p.fill("#code", "// changed")
    assert not p.inner_text("#out")
    p.select_option("#challenge", "1")
    assert p.input_value("#code") == ""
    p.reload()
    assert "Write your solution" in p.input_value("#code")


def test_runner_recovers_from_a_syntax_error_and_shows_failed_cases(page):
    page.select_option("#challenge", "1")
    page.fill("#code", "function solve(")
    page.click("#run")
    page.wait_for_function("!document.querySelector('#run').disabled")
    assert "SyntaxError" in page.inner_text("#out")
    assert page.is_enabled("#challenge")
    page.fill("#code", "function solve(input) { return 0 }")
    page.click("#run")
    page.wait_for_function("!document.querySelector('#run').disabled")
    assert page.inner_text("#out").splitlines() == [
        "Test 1: FAIL",
        "Test 2: PASS",
        "Test 3: FAIL",
    ]


@pytest.mark.parametrize(
    "challenge,expression,expected",
    [
        ("3", "Math.max(...input)", 3),
        ("4", "(input.match(/[aeiou]/gi) || []).length", 4),
        ("5", "[...new Set(input)]", 3),
    ],
)
def test_additional_challenges_run_in_the_existing_runner(
    page, challenge, expression, expected
):
    page.select_option("#challenge", challenge)
    page.fill("#code", "function solve(input) { return " + expression + " }")
    page.click("#run")
    page.wait_for_function("!document.querySelector('#run').disabled")
    assert page.inner_text("#out").count("PASS") == expected


def test_restore_only_discards_the_current_draft_after_confirmation(page):
    starter = page.input_value("#code")
    assert page.is_disabled("#restore")
    page.fill("#code", "// Keep this draft")
    page.select_option("#challenge", "1")
    page.fill("#code", "function solve(input) {return 0}")
    assert page.evaluate("""() => {
        document.getElementById('run').click()
        return document.getElementById('restore').disabled
    }""")
    page.wait_for_selector("#restore:enabled")
    assert "FAIL" in page.inner_text("#out")
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.click("#restore")
    assert "return 0" in page.input_value("#code") and "FAIL" in page.inner_text("#out")
    page.once("dialog", lambda dialog: dialog.accept())
    page.click("#restore")
    assert page.input_value("#code") == starter and page.inner_text("#out") == ""
    assert page.is_disabled("#restore") and page.locator("#code:focus").count() == 1
    page.select_option("#challenge", "0")
    assert page.input_value("#code") == "// Keep this draft"
    page.select_option("#challenge", "1")
    assert page.input_value("#code") == starter and page.is_disabled("#restore")
