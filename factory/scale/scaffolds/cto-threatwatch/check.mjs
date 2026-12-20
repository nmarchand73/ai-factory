import fs from "node:fs";
import { execSync } from "node:child_process";

execSync("node --check app.js", { stdio: "inherit" });
const js = fs.readFileSync("app.js", "utf8");
// Continuous threat detection: fail if data is assigned via innerHTML.
if (/innerHTML\s*=/.test(js)) {
  console.error("threatwatch: innerHTML assignment forbidden in app.js");
  process.exit(1);
}
console.log("threatwatch checks ok");
