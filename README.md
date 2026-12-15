# DevArena

Practice JavaScript exercises and receive immediate feedback from predefined tests.

## Overview and existing setup

Three JavaScript exercises with sandboxed test execution and timeout.

## Run locally
Serve the repository with a static HTTP server, or open index.html for basic functionality. Use a modern browser in a secure context (HTTPS or localhost).

## Deploy on Vercel
Import this repository, select Other as the framework preset, leave build and install commands empty, and serve the repository root. No dependencies or environment variables are required.

## Scope
Browser-only prototype. No server, account system, shared database or cloud synchronization. Browser end-to-end tests and live deployment have not been performed.

## Technology stack

HTML, CSS, JavaScript and browser-based sandboxed test execution.

## System architecture

```mermaid
flowchart TD
    N0["Exercise selection"] --> N1
    N1["JavaScript editor"] --> N2
    N2["Sandboxed test execution"] --> N3
    N3["Timeout and result handling"] --> N4
    N4["Pass / fail feedback"]
```

## Application workflow

```mermaid
flowchart LR
    N0["Choose an available exercise"] --> N1
    N1["Write a function"] --> N2
    N2["Run the supplied tests"] --> N3
    N3["Inspect output and failures"] --> N4
    N4["Revise code and retry"]
```

## How to use

1. Choose an available exercise.
2. Write a function.
3. Run the supplied tests.
4. Inspect output and failures.
5. Revise code and retry.

## Project structure

```text
devarena/
├── README.md
└── index.html
```

## Suggested verification checklist

- [ ] Run a correct solution and an incorrect solution.
- [ ] Check timeout behavior with a nonterminating sample.
- [ ] Use only trusted practice snippets; sandbox is not independently audited.

This is a reproducible checklist for local verification; the documentation update does not claim that these tests were executed.

## Repository and portfolio

[Source code](https://github.com/Harsh496-rajput/devarena) · [Harsh Raj portfolio](https://www.harshrajportfolio.in/)
