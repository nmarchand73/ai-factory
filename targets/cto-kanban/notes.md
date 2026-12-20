# cto-kanban

## Setup
Node >= 20 for the gate. Static HTML board.

## Dev server
`python3 -m http.server 8767` in the worktree for UX/UI review.

## Validation
`npm test` → files exist + `node --check board.js`.

## Hot spots (security)
Card titles/links from data: use textContent / safe DOM, not innerHTML.

## Design (UI/UX)
Four columns: Queued, In flight, Needs me, Done. Desktop-first, scannable.

## Always escalate
New dependencies, auth, or backend APIs.

## What this project is for
CTO Kanban for managing delivery state at a glance.

## Factory path (scale)
**Path C** — product UI. Intake must use `SURFACES: ui` (that single surface
routes both ux + ui reviewers; do not invent a surface named `ux` or `code`).
Reviewers: code + ux + ui. Gate = files + syntax. Expect `reviewing (code, ux, ui)`.
