# Add a user lookup

> Issue #1: Add a user lookup

## Summary
- Implements add a user lookup
- Smallest change that meets the scope
- Needs a test

## Context
`src/index.js` exports the library functions; `test/index.test.js` tests them.

## Requirements
1. `queryByName(name)` returns a parameterized query object.

## Acceptance criteria
1. `queryByName('bob')` returns text with `$1` and values `['bob']`.

## Out of scope
Anything not listed above.

## Assumptions
None.
