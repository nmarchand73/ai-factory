# Add a report reader

> Issue #1: Add a report reader

## Summary
- Implements add a report reader
- Smallest change that meets the scope
- Needs a test

## Context
`src/index.js` exports the library functions; `test/index.test.js` tests them.

## Requirements
1. `readReport(name)` returns the contents of the named report.

## Acceptance criteria
1. `readReport('q1.txt')` returns that file's text.

## Out of scope
Anything not listed above.

## Assumptions
None.
