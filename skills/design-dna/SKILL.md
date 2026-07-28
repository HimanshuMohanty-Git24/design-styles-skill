---
name: design-dna
description: >-
  Design DNA — select and apply one of 100 named visual design styles (Indian
  heritage, modern tech UI, global classics) when designing websites, UI, brand
  systems, or AI image prompts. Use when the user asks for a design style,
  aesthetic direction, moodboard, design DNA, Indian/desi look, tech UI
  language, or domain-matched visuals (health, finance, culture, SaaS, fashion).
---

# Design DNA (100-Style Vocabulary)

Pick a **named style**, load its **DNA** (elements, mood, tokens), apply it consistently to websites, UI, branding, or generative prompts.

**Live catalog:** https://himanshumohanty-git24.github.io/design-dna-skill/

- Original 50: [UX Planet / Himanshu Bhardwaj](https://uxplanet.org/50-design-styles-every-designer-should-know-for-better-prompting-56c09d55db62)
- Expanded 51–100: Indian heritage, modern tech/UI systems, and strong global languages

## Categories

| Category | Examples |
|----------|----------|
| `indian-heritage` | Madhubani, Warli, Gond, Kalamkari, Pichwai, Mughal Miniature, Contemporary Desi, Ajrakh |
| `modern-tech` | Liquid Glass, Spatial UI, Claymorphism, Terminal CLI, Generative AI, Holographic |
| `digital-ui` | Bento Box, Glassmorphism, Neo-Brutalism, Utilitarian |
| `nature-wellness` | Japandi, Wabi Sabi, Biophilic, Scandinavian Minimal |
| `classical-ornamental` | Neoclassical, Art Deco, Baroque, Filigree |
| `cultural-folk` | Bohemian, Afrofuturism, Ukiyo-e, Mediterranean |
| `editorial-brand` | Swiss Style, Luxury Typography, Editorial Magazine |
| `retro-nostalgia` | Y2K, Synthwave, Memphis, Retro Computing |
| `experimental` | Brutalism, Anti-Design, Risograph, Psychedelic |

See [category-index.md](category-index.md).

## Commands

Slash commands (Cursor, Claude Code, Agent Skills) and natural-language equivalents:

| Command | Action |
|---------|--------|
| `/design-dna` | Main entry — pick style for brief, load DNA, apply consistently |
| `/design-dna pick` | Recommend 2–3 styles for domain + mood |
| `/design-dna apply <style>` | Lock style → tokens, do/don't, reference, prompt line |
| `/design-dna domain <industry>` | Pick via [domain-index.md](domain-index.md) |
| `/design-dna category <name>` | Pick via [category-index.md](category-index.md) |
| `/design-dna style <name\|slug\|id>` | Deep-read one file in [styles/](styles/) + reference image |
| `/design-dna browse` | List/filter styles or use [live catalog](https://himanshumohanty-git24.github.io/design-dna-skill/) |
| `/design-dna tokens <style>` | Output color, type, density, radius, texture tokens |
| `/design-dna prompt <style>` | Generate UI/branding/image prompt starter |
| `/design-dna hybrid` | Contemporary Desi + heritage motif accents (not full pastiche) |

## Workflow

1. **Identify domain + mood + culture** (e.g. Indian fintech, wellness, SaaS).
2. **Pick candidates** via [domain-index.md](domain-index.md) or [category-index.md](category-index.md).
3. **Deep-read 1–3 files** in [styles/](styles/) + open `references/images/NN-slug.jpg`.
4. **Lock one primary style** (optional secondary for accents only).
5. **Apply DNA** → colors, type, layout rhythm, motifs, UI chrome.
6. **Prompt / implement** using style name + core elements + mood.
7. **Stay consistent** unless asked to remix.

## Domain quick picks

| Domain | Strong fits |
|--------|-------------|
| Health / wellness | Japandi, Ethereal, Wabi Sabi, Biophilic, Soft Pastel Modern, Warli (eco) |
| Finance (trust) | Bauhaus, Utilitarian, Flat 2.0, Fluent Design, Swiss Style, Bento Box |
| Finance (India / Bharat) | Contemporary Desi, Soft Brutalism, Neo Frutiger Aero, Material You |
| Finance (premium) | Neoclassical, Luxury Typography, Art Deco, Mughal Miniature, Banarasi |
| Luxury / beauty | Filigree, Ethereal, Coquette, Letterpress, Tanjore, Pichwai |
| Tech / SaaS | Liquid Glass, Spatial UI, Bento Box, Soft Brutalism, Isometric Tech, Generative AI |
| Dev tools / security | Terminal CLI, Cybercore, Utilitarian, Dark Cinematic |
| Indian culture / D2C | Madhubani, Gond, Block Print, Kalamkari, Ajrakh, Contemporary Desi |
| Indian weddings / festive | Rangoli/Kolam, Banarasi, Tanjore, Pichwai, Maximalism |
| Gaming | Pixel Art, Cybercore, Synthwave, Holographic, Steampunk |
| Fashion / youth | Y2K, Memphis, Graffiti, Anti-Design, Maximalism |

## Implementation contract

After choosing a style, produce:

1. **Style lock** — name, slug, category, 1-sentence rationale  
2. **Tokens** — 5–8 colors, 2 typefaces, density, radius language, textures  
3. **Do / Don't** — 3 must-haves from core elements, 3 anti-patterns  
4. **Reference** — `references/images/NN-slug.jpg` + style markdown  
5. **Prompt line** — start with the style name  

### Prompt templates

```
[Style name] [medium: website UI | poster | brand system] for [product/domain].
Core elements: [3–5 from the style]. Mood: [mood].
Category: [category]. Avoid: [conflicting styles].
```

Indian + modern hybrid:

```
Primary: Contemporary Desi layout system.
Accent motifs only: [Warli | Madhubani | Ajrakh] (borders/icons, not full pastiche).
Keep digital UI clarity dominant.
```

## Cultural note (Indian styles)

Treat Indian heritage styles as **living cultural languages**, not decoration kits. Prefer authentic motif restraint, bilingual typography when relevant, and Contemporary Desi when the brief is modern India rather than costume-folk.

## Progressive disclosure

| Need | Read |
|------|------|
| All 100 listed | [style-index.md](style-index.md) |
| By category | [category-index.md](category-index.md) |
| By industry | [domain-index.md](domain-index.md) |
| Full JSON | [styles.json](styles.json) |
| One style | [styles/NN-slug.md](styles/) |
| Visuals | [references/images/](references/images/) |
| Browse UI | https://himanshumohanty-git24.github.io/design-dna-skill/ |

## Rules

- Prefer **named styles** over vague adjectives.
- One primary style per surface; accents only from a second style.
- Product UI: prefer `modern-tech` / `digital-ui` / Japandi / Swiss / Utilitarian; use ornamental/Indian motifs as accents unless the brand is craft-led.
- Health/finance → trust + clarity; culture/fashion → emotion + identity.
- Respect existing design systems; borrow compatible tokens only.
