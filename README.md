# Design Styles Skill

**100 named visual design styles** for AI agents — Indian heritage, modern tech UI, and global classics.

Works across **Cursor**, **Claude Code**, **Codex**, **GitHub Copilot**, **OpenCode-compatible** agents, and anything that supports the [Agent Skills](https://agentskills.io) open standard.

Browse the catalog: open [`catalog/index.html`](catalog/index.html) after cloning.

---

## Install (recommended)

### One command (skills.sh ecosystem)

```bash
npx skills add HimanshuMohanty-Git24/design-styles-skill@design-styles -g -y
```

Replace only if you fork under a different GitHub user.

### Manual install by tool

Clone or copy `skills/design-styles/` into the path your agent reads:

| Tool | Project path | Global path |
|------|--------------|-------------|
| **Cursor** | `.cursor/skills/design-styles/` | `~/.cursor/skills/design-styles/` |
| **Claude Code** | `.claude/skills/design-styles/` | `~/.claude/skills/design-styles/` |
| **Codex** | `.codex/skills/design-styles/` | `~/.codex/skills/design-styles/` |
| **Generic / OpenCode-style** | `.agents/skills/design-styles/` | `~/.agents/skills/design-styles/` |

Quick copy examples:

```bash
# Cursor (global)
cp -r skills/design-styles ~/.cursor/skills/

# Claude Code (global)
cp -r skills/design-styles ~/.claude/skills/

# Project-local (Cursor)
mkdir -p .cursor/skills && cp -r skills/design-styles .cursor/skills/
```

On Windows (PowerShell):

```powershell
Copy-Item -Recurse skills\design-styles $HOME\.cursor\skills\
Copy-Item -Recurse skills\design-styles $HOME\.claude\skills\
```

---

## What you get

| Path | Purpose |
|------|---------|
| `skills/design-styles/SKILL.md` | Agent instructions + selection workflow |
| `skills/design-styles/styles.json` | Full machine-readable catalog (100 styles) |
| `skills/design-styles/styles/*.md` | Per-style deep dives + prompt starters |
| `skills/design-styles/domain-index.md` | Pick by industry (health, finance, India, SaaS…) |
| `skills/design-styles/category-index.md` | Indian / modern-tech / editorial / … |
| `skills/design-styles/references/images/` | Compressed style reference images |
| `catalog/` | Human-browsable HTML gallery |

### Categories

- **Indian heritage** — Madhubani, Warli, Gond, Kalamkari, Pichwai, Contemporary Desi, …
- **Modern tech** — Liquid Glass, Spatial UI, Claymorphism, Terminal, Generative AI, …
- **Digital UI / editorial / nature / retro / experimental** — full set of 100

---

## Usage for agents

Once installed, ask things like:

- “Use the design-styles skill — pick a style for an Indian fintech app”
- “Build a wellness landing page in Japandi / Wabi Sabi”
- “/design-styles for a luxury fashion brand”

The agent should: pick a named style → read its markdown + image → lock tokens → implement consistently.

---

## Source

- Styles 01–50 adapted from [UX Planet — 50 Design Styles…](https://uxplanet.org/50-design-styles-every-designer-should-know-for-better-prompting-56c09d55db62) (Himanshu Bhardwaj)
- Styles 51–100 authored for this skill (Indian heritage, modern tech, global)
- Reference images: Wikimedia / Openverse / Unsplash / Flickr where available; a few UI mockup references generated for trends without good stock photos

---

## License

- **Skill text & structure:** MIT (see [LICENSE](LICENSE))
- **Third-party photos:** retain their original licenses (see `image_credit` fields in `styles.json`). Do not assume all images are MIT.

---

## Develop locally

```bash
# from the Design workspace that builds this package
python scripts/build_publish_package.py
```

Then sync or push the `publish/design-styles-skill/` folder as this repository.
