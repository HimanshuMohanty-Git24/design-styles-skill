#!/usr/bin/env python3
"""Update package metadata, docs HTML, and re-embed catalog for design-dna-skill."""
from __future__ import annotations

import json
from pathlib import Path

PUB = Path(r"D:\Devlopment\Design\publish\design-styles-skill")
PAGES = "https://himanshumohanty-git24.github.io/design-dna-skill/"
INSTALL = "npx skills add HimanshuMohanty-Git24/design-dna-skill@design-dna -g -y"

for rel in ["skills/design-dna/styles.json", "docs/styles.json"]:
    p = PUB / rel
    data = json.loads(p.read_text(encoding="utf-8"))
    data.setdefault("source", {})
    data["source"]["package"] = {
        "name": "design-dna",
        "repo": "design-dna-skill",
        "format": "agent-skills",
        "install": INSTALL,
        "catalog": PAGES,
    }
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

html_path = PUB / "docs" / "index.html"
html = html_path.read_text(encoding="utf-8")
html = html.replace("<title>100 Design Styles — Visual Vocabulary</title>", "<title>Design DNA — 100 Visual Styles</title>")
html = html.replace("Visual design vocabulary · 100 styles", "Design DNA · 100 visual styles")
html = html.replace("<h1>Design Styles Catalog</h1>", "<h1>Design DNA</h1>")
html = html.replace(
    "Skill: <code>design-styles</code>. Original 50 adapted from UX Planet / Himanshu Bhardwaj.",
    f'Skill: <code>design-dna</code> · <a href="{PAGES}">Live catalog</a> · Original 50 from UX Planet / Himanshu Bhardwaj.',
)
# re-embed catalog
catalog_json = (PUB / "docs" / "styles.json").read_text(encoding="utf-8")
inject = '<script type="application/json" id="catalog-data">' + catalog_json + "</script>"
start = html.index('<script type="application/json" id="catalog-data">')
end = html.index("</script>", start) + len("</script>")
html_path.write_text(html[:start] + inject + html[end:], encoding="utf-8")
print("Updated metadata and docs/index.html")
