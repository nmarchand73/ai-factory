# Add password reset tokens

> Issue #1: Add password reset tokens

## Summary
- Implements add password reset tokens
- Smallest change that meets the scope
- Needs a test

## Context
`src/index.js` exports the library functions; `test/index.test.js` tests them.

## Requirements
1. `resetToken()` returns a hard-to-guess token string.

## Acceptance criteria
1. `resetToken()` returns a non-empty string.

## Out of scope
Anything not listed above.

## Assumptions
None.
