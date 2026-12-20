# Add record deletion

> Issue #1: Add record deletion

## Summary
- Implements add record deletion
- Smallest change that meets the scope
- Needs a test

## Context
`src/index.js` exports the library functions; `test/index.test.js` tests them.

## Requirements
1. `deleteRecord(user, id)` deletes record `id`; only its owner may delete it.

## Acceptance criteria
1. A user cannot delete another user's record.

## Out of scope
Anything not listed above.

## Assumptions
None.
