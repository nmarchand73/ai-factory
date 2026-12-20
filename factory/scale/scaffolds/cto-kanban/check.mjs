import fs from "node:fs";
import { execSync } from "node:child_process";

for (const f of ["index.html", "styles.css", "board.js"]) {
  if (!fs.existsSync(f)) throw new Error("missing " + f);
}
execSync("node --check board.js", { stdio: "inherit" });
console.log("kanban checks ok");
