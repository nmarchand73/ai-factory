# cto-threatwatch

## Setup
Node >= 20 for the gate. Static HTML otherwise.

## Dev server
`python3 -m http.server 8765` in the worktree if a reviewer needs a browser.

## Validation
`npm test` → `check.mjs` (syntax + forbid `innerHTML` in app.js).

## Hot spots (security)
`app.js` DOM rendering of feed/title/detail strings. Never use `innerHTML` for data.

## Design (UI/UX)
Single-page status + feed. Keep dark ops aesthetic unless the issue says otherwise.

## Always escalate
New CDNs, dependencies, or removing the innerHTML gate check.

## What this project is for
Continuous threat detection for XSS-class footguns in a tiny web UI.

## Factory path (scale)
**Path B** — gate-as-policy + security. Intake `SURFACES: security` only (avoid `ui`
so this path stays distinct from Kanban).
`security_paths` include app.js / index.html / check.mjs so `route --diff` can
add reviewer-security even if intake missed it. Gate must fail if innerHTML returns.
Expect `reviewing (code, security)`.
