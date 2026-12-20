import test from "node:test";
import assert from "node:assert/strict";
import { identity, flakyUpstream } from "../index.js";

test("identity", () => {
  assert.equal(identity(1), 1);
});

test("flakyUpstream fails then succeeds", async () => {
  const fn = await flakyUpstream(3);
  await assert.rejects(fn, /ECONNRESET|503/);
  await assert.rejects(fn, /ECONNRESET|503/);
  const ok = await fn();
  assert.equal(ok.status, 200);
  assert.equal(ok.body.asset, "lampe.glb");
});
