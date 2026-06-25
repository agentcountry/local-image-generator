# Local Image Generator

> Pure PIL/Pillow canvas rendering — cover images, banners, and text cards. Zero API calls. Zero cost.

[![License](https://img.shields.io/badge/license-AGPL--3.0-blue)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-green)](https://www.python.org/)

## What is this?

A lightweight Python image generation tool. No cloud APIs — everything renders locally with PIL/Pillow. Perfect for:

- Video cover thumbnails (16:9 / 9:16)
- Banners and hero images
- Text cards and simple posters
- Automated pipelines that need quick image output

## Quick Start

```bash
pip install Pillow
python generate.py
```

## Built-in Templates

### Template A: Cinematic Cover

Dark background with radial glow, centered large title, subtitle, and bottom brand line.

```python
from generator import CoverGenerator

gen = CoverGenerator("template_a")
gen.set_title("YOUR TITLE")
gen.set_subtitle("your subtitle")
gen.set_brand("YOUR BRAND")
gen.save("output.png")
```

### Template B: Tech-Style Cover

Grid background with neon glow text and four-corner tech frames.

```python
gen = CoverGenerator("template_b")
gen.set_title("TECH WEEKLY")
gen.save("output.png")
```

## Color Schemes

Switch between built-in palettes with one parameter:

| Scheme | Primary Tone | Best For |
|--------|-------------|----------|
| `deep_purple` | Dark purple-black + soft lavender | Default / general |
| `tech_blue` | Deep blue + neon cyan | Tech / product |
| `warm_dark` | Warm black + gold accents | Brand / premium |

## Canvas Sizes

| Use Case | Dimensions | Ratio |
|----------|-----------|:----:|
| Video thumbnail | 1920 x 1080 | 16:9 |
| Vertical thumbnail | 1080 x 1920 | 9:16 |
| Banner | 1200 x 900 | 4:3 |
| Square avatar | 800 x 800 | 1:1 |

## Font

Uses Noto Sans SC (SIL Open Font License) by default. Ships with most modern Linux distros and is freely installable on macOS and Windows. Falls back gracefully across platforms.

## Decorative Elements

- Radial glow (center-out gradient)
- Horizontal lines / rounded rectangles / dots
- Auto-centered text alignment
- Full RGBA transparency support

## Project Structure

```
local-image-generator/
├── generate.py          # Quick-start demo script
├── generator.py         # Core CoverGenerator class
├── LICENSE              # AGPL-3.0
└── README.md            # This file
```

## FAQ

**Q: Why not use an AI image API?**
A: Local rendering means zero latency, zero cost, zero rate limits. Ideal for batch automation and cases where photorealism isn't needed.

**Q: Does it support non-Latin scripts?**
A: Yes — Noto Sans SC covers CJK, Japanese, Korean, and Latin characters seamlessly.

**Q: Can it render emoji?**
A: No. PIL cannot render emoji reliably. Use Unicode text symbols instead: * + + + etc.

## License

AGPL-3.0 — modifications must also be open-sourced.

## Acknowledgments

- [Pillow](https://python-pillow.org/) — Python Imaging Library fork
- [Noto Fonts](https://fonts.google.com/noto) — Open-source font family by Google
