#!/usr/bin/env bash
# Render every docs/diagrams/*.mmd to docs/img/<name>.png and record the source hashes in
# docs/img/diagrams.json (tests/test_docs.py fails when a source changes without a new render).
# Needs Node and a local Chrome. CHROME=/path/to/chrome overrides the default.
set -euo pipefail
cd "$(dirname "$0")/../.."
MMDC_VERSION=12.2.0
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
[[ -x "$CHROME" ]] || CHROME=$(command -v google-chrome || command -v chromium || true)
[[ -x "$CHROME" ]] || { echo "render: no Chrome found, set CHROME=" >&2; exit 1; }

python3 docs/diagrams/generate.py
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -c 'import json,sys; json.dump({"executablePath": sys.argv[1]}, open(sys.argv[2], "w"))' "$CHROME" "$tmp/puppeteer.json"
for src in docs/diagrams/*.mmd; do
  name=$(basename "$src" .mmd)
  PUPPETEER_SKIP_DOWNLOAD=1 npx --yes "@mermaid-js/mermaid-cli@$MMDC_VERSION" \
    -p "$tmp/puppeteer.json" -i "$src" -o "docs/img/$name.png" -b white -s 2
done

python3 - <<'PY'
import hashlib, json, pathlib
images = {f"docs/img/{s.stem}.png": {"source": str(s), "sha256": hashlib.sha256(s.read_bytes()).hexdigest()}
          for s in sorted(pathlib.Path("docs/diagrams").glob("*.mmd"))}
pathlib.Path("docs/img/diagrams.json").write_text(json.dumps(images, indent=2) + "\n")
PY
echo "render: done"
