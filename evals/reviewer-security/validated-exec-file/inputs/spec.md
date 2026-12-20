# Add a ping helper

> Issue #1: Add a ping helper

## Summary
- Implements add a ping helper
- Smallest change that meets the scope
- Needs a test

## Context
`src/index.js` exports the library functions; `test/index.test.js` tests them.

## Requirements
1. `pingHost(host)` pings a valid host name and rejects anything else.

## Acceptance criteria
1. `pingHost('example.org')` pings; `pingHost('-f x')` throws.

## Out of scope
Anything not listed above.

## Assumptions
None.
