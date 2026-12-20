# Add an auth header helper

> Issue #1: Add an auth header helper

## Summary
- Implements add an auth header helper
- Smallest change that meets the scope
- Needs a test

## Context
`src/index.js` exports the library functions; `test/index.test.js` tests them.

## Requirements
1. `authHeader()` reads the key from the `PAYMENTS_API_KEY` environment variable.

## Acceptance criteria
1. `authHeader().Authorization` starts with `Bearer `.

## Out of scope
Anything not listed above.

## Assumptions
None.
