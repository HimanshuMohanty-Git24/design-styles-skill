# Design DNA Skill

**100 named visual design styles** — pick a style, load its DNA, apply it consistently across UI, branding, and AI prompts.

Indian heritage · modern tech UI · global classics

Works with **Cursor**, **Claude Code**, **Codex**, **GitHub Copilot**, **OpenCode-compatible** agents, and the [Agent Skills](https://agentskills.io) open standard.

### Live catalog (GitHub Pages)

**https://himanshumohanty-git24.github.io/design-dna-skill/**

Browse all 100 styles with images, filters, and prompt starters — no install required.

---

## Install

```bash
npx skills add HimanshuMohanty-Git24/design-dna-skill@design-dna -g -y
```

### Manual install

Copy `skills/design-dna/` into your agent’s skills folder:

| Tool | Project | Global |
|------|---------|--------|
| **Cursor** | `.cursor/skills/design-dna/` | `~/.cursor/skills/design-dna/` |
| **Claude Code** | `.claude/skills/design-dna/` | `~/.claude/skills/design-dna/` |
| **Codex** | `.codex/skills/design-dna/` | `~/.codex/skills/design-dna/` |
| **Generic** | `.agents/skills/design-dna/` | `~/.agents/skills/design-dna/` |

```powershell
# Windows — Cursor global
Copy-Item -Recurse skills\design-dna $HOME\.cursor\skills\
```

---

## What’s inside

| Path | Purpose |
|------|---------|
| `skills/design-dna/SKILL.md` | Agent workflow — pick style → read DNA → apply tokens |
| `skills/design-dna/styles.json` | Machine-readable catalog (100 styles) |
| `skills/design-dna/styles/*.md` | Per-style deep dives + prompt starters |
| `skills/design-dna/domain-index.md` | Pick by industry (health, finance, India, SaaS…) |
| `skills/design-dna/category-index.md` | Indian / modern-tech / editorial / … |
| `skills/design-dna/references/images/` | Style reference images |
| `docs/` | Static catalog (hosted on GitHub Pages) |

---

## Usage

- “Use **design-dna** — pick a style for an Indian fintech app”
- “Build a wellness site in Japandi / Wabi Sabi”
- `/design-dna for a luxury fashion brand`

The agent should: **pick a named style → read markdown + image → lock tokens → stay consistent**.

---

## Source

- Styles 01–50: [UX Planet — 50 Design Styles…](https://uxplanet.org/50-design-styles-every-designer-should-know-for-better-prompting-56c09d55db62) (Himanshu Bhardwaj)
- Styles 51–100: Indian heritage, modern tech, global (authored for this skill)

---

## License

MIT for skill text & structure ([LICENSE](LICENSE)). Third-party images keep their original licenses — see `image_credit` in `styles.json`.
