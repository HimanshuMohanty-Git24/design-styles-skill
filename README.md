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

## Commands

Type `/` in Cursor, Claude Code, or any Agent Skills–compatible chat to invoke **design-dna**. Natural-language prompts work too — these slash forms are shortcuts.

| Command | What it does |
|---------|----------------|
| `/design-dna` | **Main entry** — read the brief, pick a named style, load its DNA, apply tokens consistently |
| `/design-dna pick` | Recommend **2–3 styles** for a product/domain/mood (reads `domain-index.md` + `category-index.md`) |
| `/design-dna apply <style>` | **Lock one style** and output the full contract: tokens, do/don't, reference image, prompt line |
| `/design-dna domain <industry>` | Pick by industry — e.g. `health`, `finance`, `saas`, `indian-d2c`, `gaming`, `fashion` |
| `/design-dna category <name>` | Pick by category — e.g. `indian-heritage`, `modern-tech`, `editorial-brand`, `retro-nostalgia` |
| `/design-dna style <name\|slug\|id>` | Deep-read one style — e.g. `japandi`, `51-madhubani`, `71-liquid-glass` |
| `/design-dna browse` | Open the [live catalog](https://himanshumohanty-git24.github.io/design-dna-skill/) or list/filter all 100 styles |
| `/design-dna tokens <style>` | Extract **design tokens** — colors, typefaces, density, radius, textures |
| `/design-dna prompt <style>` | Generate a **prompt starter** for UI, branding, or image generation |
| `/design-dna hybrid` | **Indian + modern UI** — Contemporary Desi base with heritage motifs as accents only |

### Examples

```
/design-dna for an Indian fintech app landing page
/design-dna pick wellness startup, calm and trustworthy
/design-dna apply Japandi
/design-dna domain finance
/design-dna category indian-heritage
/design-dna style madhubani
/design-dna tokens liquid-glass
/design-dna prompt bento-box for a SaaS dashboard
/design-dna hybrid — modern Bharat D2C with Warli accents
```

### What the agent does

1. **Pick** a named style (not vague adjectives) via domain, category, or direct name
2. **Read** the style markdown + reference image in `skills/design-dna/`
3. **Lock** tokens and produce do/don't rules
4. **Apply** consistently across UI, branding, or generative prompts

---

## Usage (natural language)

- “Use **design-dna** — pick a style for an Indian fintech app”
- “Build a wellness site in Japandi / Wabi Sabi”
- “Lock design DNA for a luxury fashion brand”

Same as the slash commands above — the agent should: **pick a named style → read markdown + image → lock tokens → stay consistent**.

---

## Source

- Styles 01–50: [UX Planet — 50 Design Styles…](https://uxplanet.org/50-design-styles-every-designer-should-know-for-better-prompting-56c09d55db62) (Himanshu Bhardwaj)
- Styles 51–100: Indian heritage, modern tech, global (authored for this skill)

---

## License

MIT for skill text & structure ([LICENSE](LICENSE)). Third-party images keep their original licenses — see `image_credit` in `styles.json`.
