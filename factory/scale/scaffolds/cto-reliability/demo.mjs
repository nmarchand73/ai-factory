#!/usr/bin/env node
/** CLI : chargement flaky d’un asset 3D. Issue #1 → retryWithBackoff. */
import { flakyUpstream } from "./index.js";

const c = {
  reset: "\x1b[0m",
  dim: "\x1b[2m",
  bold: "\x1b[1m",
  accent: "\x1b[38;2;126;182;255m",
  warn: "\x1b[38;2;217;137;122m",
  ok: "\x1b[38;2;111;191;143m"
};

console.log();
console.log(`${c.accent}${c.bold}  Studio 3D${c.reset}`);
console.log(`${c.dim}  GET cdn.example/lampe.glb${c.reset}`);
console.log();

const load = await flakyUpstream(3);
for (let i = 1; i <= 3; i++) {
  try {
    const result = await load();
    console.log(
      `${c.ok}${c.bold}  ✓  ${result.status} OK${c.reset}  ${c.dim}${result.body.asset} · ${result.attempts} essais${c.reset}`
    );
    break;
  } catch (e) {
    console.warn(`${c.warn}  ✕  ${e.message}${c.reset}`);
  }
}
console.log();
