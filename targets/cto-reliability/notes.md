# cto-reliability

## Setup
Node >= 20. No dependencies.

## Dev server
None (console library).

## Validation
`npm test`.

## Hot spots (security)
None.

## Design (UI/UX)
No UI.

## Always escalate
New dependencies or CI workflow changes.

## What this project is for
Continuous reliability primitives for scripts and automation.
Demo: Chaos Kitten + retryWithBackoff via `node demo.mjs`.

## Factory path (scale)
**Path A** — console/library. Intake `SURFACES: none` (not ui/security).
Reviewers: code only (from risk). Gate = unit tests. Expect `reviewing (code)`.
