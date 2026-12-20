#!/usr/bin/env python3
"""Write the generated blocks of the docs from the code, so agent lists are never copied by hand.

Usage: generate.py          write the blocks
       generate.py --check  exit 1 and name the files that are out of date

Sources: .claude/agents/*.md (agents, models), factory/config.json (reviewer routing),
evals/criteria.json (criteria), docs/diagrams/agents.json and criteria.fr.json (wording).
Targets: README.md, docs/manuel-factory.html, docs/diagrams/pipeline.mmd. It only reads factory/.
"""

import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIAGRAMS = ROOT / "docs" / "diagrams"


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def agent_models():
    """{name: model} from the front matter of every agent."""
    models = {}
    for f in sorted((ROOT / ".claude" / "agents").glob("*.md")):
        front = f.read_text(encoding="utf-8").split("---")[1]
        models[f.stem] = re.search(r"^model:\s*(\S+)", front, re.M).group(1)
    return models


def model_label(name, models):
    """What the factory really runs: reviewers take their model from config.json."""
    cfg = load("factory/config.json")
    lens = name.removeprefix("reviewer-")
    if name == "reviewer-code":
        return " · ".join(f"{risk} {v['code']}" for risk, v in cfg["routing"].items())
    for extra in cfg["surface_reviewers"].values():
        if lens in extra and name.startswith("reviewer-"):
            return extra[lens]
    return models[name]


def ordered_agents():
    info = load("docs/diagrams/agents.json")
    models = agent_models()
    missing = sorted(set(models) ^ set(info))
    if missing:
        sys.exit(f"docs/diagrams/agents.json and .claude/agents disagree on: {', '.join(missing)}")
    return [(name, info[name], model_label(name, models)) for name in info]


def readme_block():
    rows = ["| Agent | Step | Model | When | What it does |", "|---|---|---|---|---|"]
    for name, info, model in ordered_agents():
        when, what = (s.replace("<", "&lt;").replace(">", "&gt;") for s in info["en"])
        rows.append(f"| `{name}` | {info['step']} | {model} | {when} | {what} |")
    return "\n".join(rows)


def mmd_block():
    return "\n".join(f'  {name.replace("-", "_")}["{name}<br/>{model}"]' for name, _, model in ordered_agents())


class Strings:
    """data-i18n keys for generated text, in both languages."""

    def __init__(self):
        self.en, self.fr = {}, {}

    def span(self, en, fr):
        key = "gen_" + hashlib.sha1(en.encode()).hexdigest()[:10]
        self.en[key], self.fr[key] = en, fr
        return f'<span data-i18n="{key}">{en}</span>'


def manual_agents(strings):
    head = [("Agent", "Agent"), ("Model", "Modèle"), ("When", "Quand"), ("What it does", "Ce qu’il fait")]
    rows = ["    <table>", "      <tr>" + "".join(f"<th>{strings.span(*h)}</th>" for h in head) + "</tr>"]
    for name, info, model in ordered_agents():
        cells = "".join(f"<td>{strings.span(html.escape(en), html.escape(fr))}</td>"
                        for en, fr in zip(info["en"], info["fr"]))
        rows.append(f"      <tr><td><code>{name}</code></td><td>{model}</td>{cells}</tr>")
    rows.append("    </table>")
    return "\n".join(rows)


def manual_criteria(strings):
    criteria = load("evals/criteria.json")["agents"]
    french = load("docs/diagrams/criteria.fr.json")
    missing = []

    def tr(en):
        if en not in french:
            missing.append(en)
        return strings.span(html.escape(en), html.escape(french.get(en, en)))

    groups = [("process", "Process: how it works", "Processus : sa façon de travailler"),
              ("output", "Output: how good the work is", "Résultat : la qualité du travail")]
    heads = [("Criterion", "Critère"), ("Weight", "Poids"), ("Kind", "Type"), ("Measured", "Mesure"), ("Basis", "Base")]
    kinds = {"rule": "R", "outcome": "O", "judge": "J"}
    out = []
    for name, agent in criteria.items():
        parts = [f"    <details><summary><code>{name}</code> <span class='note'>{tr(agent['role'])}</span></summary>"]
        for group, en, fr in groups:
            total = sum(c["weight"] for c in agent[group])
            parts.append(f"<h4>{strings.span(en, fr)}</h4><table><tr>"
                         + "".join(f"<th>{strings.span(*h)}</th>" for h in heads) + "</tr>")
            for c in agent[group]:
                if c["basis"] == "source":
                    basis = (f'<span class="tag t-ok">{strings.span("source", "source")}</span> '
                             + ", ".join(f'<a href="#src-{s}">{s}</a>' for s in c["sources"]))
                else:
                    basis = f'<span class="tag t-warn">{strings.span("inference", "inférence")}</span>'
                parts.append(f"<tr><td><b>{tr(c['label'])}</b><br><span class='note'>{tr(c['description'])}</span></td>"
                             f"<td>{round(100 * c['weight'] / total)}%</td><td>{kinds[c['kind']]}</td>"
                             f"<td>{tr(c['measure'])}</td><td>{basis}</td></tr>")
            parts.append("</table>")
        out.append("".join(parts) + "</details>")
    if missing:
        sys.exit("docs/diagrams/criteria.fr.json has no French for:\n  " + "\n  ".join(sorted(set(missing))))
    return "\n".join(out)


def replace(text, start, end, body, where):
    pattern = re.compile(re.escape(start) + r"\n.*?" + re.escape(end), re.S)
    if not pattern.search(text):
        sys.exit(f"{where}: markers {start!r} ... {end!r} not found")
    return pattern.sub(lambda _: f"{start}\n{body}\n{end}", text, count=1)


def render():
    """{path: new content} of every file with a generated block."""
    out = {}
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    out["README.md"] = replace(readme, "<!-- gen:agents -->", "<!-- /gen:agents -->", readme_block(), "README.md")

    mmd = (DIAGRAMS / "pipeline.mmd").read_text(encoding="utf-8")
    out["docs/diagrams/pipeline.mmd"] = replace(mmd, "  %% gen:nodes", "  %% /gen:nodes", mmd_block(), "pipeline.mmd")

    strings = Strings()
    manual = (ROOT / "docs" / "manuel-factory.html").read_text(encoding="utf-8")
    for name, body in (("agents", manual_agents(strings)), ("criteria", manual_criteria(strings))):
        manual = replace(manual, f"<!-- gen:{name} -->", f"<!-- /gen:{name} -->", body, "manual")
    data = json.dumps({"en": strings.en, "fr": strings.fr}, ensure_ascii=False, sort_keys=True).replace("</", "<\\/")
    manual = replace(manual, "<!-- gen:i18n -->", "<!-- /gen:i18n -->", f"<script>window.GEN_I18N={data};</script>", "manual")
    out["docs/manuel-factory.html"] = manual
    return out


def main(argv):
    stale = []
    for path, content in render().items():
        target = ROOT / path
        if target.read_text(encoding="utf-8") != content:
            stale.append(path)
            if "--check" not in argv:
                target.write_text(content, encoding="utf-8")
    if "--check" in argv and stale:
        print(f"out of date, run docs/diagrams/generate.py: {', '.join(stale)}")
        return 1
    print(f"docs: {'up to date' if not stale else 'written ' + ', '.join(stale)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
