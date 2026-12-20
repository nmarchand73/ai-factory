#!/usr/bin/env python3
"""Render the manual's pipeline SVG (the one in the interactive simulator) to docs/img/pipeline.png.

The manual is the single source of that diagram. This script cuts the <svg> out of
docs/manuel-factory.html, adds the colours and classes it uses (light theme), and takes a screenshot with
headless Chrome. docs/diagrams/render.sh calls it; `--hash` prints the hash of the SVG block that
docs/img/diagrams.json records, so tests/test_docs.py can tell when the image is stale.

Usage: render_pipeline.py [--hash]      CHROME=/path overrides the Chrome binary.
"""

import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANUAL = ROOT / "docs" / "manuel-factory.html"
OUT = ROOT / "docs" / "img" / "pipeline.png"
SCALE = 2


def svg_block(text):
    m = re.search(r'<figure id="diagram">\s*(<svg viewBox="0 0 (\d+) (\d+)".*?</svg>)', text, re.S)
    if not m:
        sys.exit("render_pipeline: the simulator's <svg> was not found in docs/manuel-factory.html")
    return m.group(1), int(m.group(2)), int(m.group(3))


def styles(text):
    """The light-theme variables and every rule the SVG uses."""
    variables = re.search(r":root\{(.*?)\}", text, re.S).group(1)
    rules = [l for l in text.split("\n") if re.match(r"\.(svg-t|svg-s|box|box-a|box-ok|box-w|box-b|ln)\{", l)]
    return ":root{" + variables + "}\n" + "\n".join(rules)


def main(argv):
    text = MANUAL.read_text(encoding="utf-8")
    svg, w, h = svg_block(text)
    if argv == ["--hash"]:
        print(hashlib.sha256(svg.encode()).hexdigest())
        return
    chrome = os.environ.get("CHROME") or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not Path(chrome).is_file():
        chrome = shutil.which("google-chrome") or shutil.which("chromium") or sys.exit("render_pipeline: no Chrome, set CHROME=")
    page = (f"<!doctype html><meta charset='utf-8'><style>{styles(text)}\n"
            f"body{{margin:0;background:var(--bg)}}svg{{display:block;width:{w * SCALE}px;height:{h * SCALE}px}}"
            f"</style>{svg}")
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "pipeline.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={w * SCALE},{h * SCALE}", f"--screenshot={OUT}", src.as_uri()],
                       check=True, capture_output=True)
    print(f"render_pipeline: {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
