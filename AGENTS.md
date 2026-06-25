# AGENTS.md — Guidance for AI Agents

## When to Load This Repo

This is a pure-Python image generation library. Load it when:
- User needs to generate cover images, banners, or text cards offline
- User wants a zero-API-cost image generation solution
- User is building an automated pipeline that needs quick image output

## Architecture

- `generator.py` — Core `CoverGenerator` class with two templates
- `generate.py` — Quick-start demo script
- Template A: Cinematic cover with radial glow, centered text, brand line
- Template B: Tech-style cover with grid background, neon glow text, corner frames

## Key Conventions

- Font: Noto Sans SC (SIL Open Font License) with cross-platform auto-discovery
- Color schemes: defined in `SCHEMES` dict; extend by adding entries
- All text must be English in public-facing content
- Images save as PNG for lossless quality

## Dependencies

- `Pillow` only — no other dependencies
- Python 3.8+

## Testing

```bash
python generate.py
ls -la sample_cover.png sample_tech.png
```
