"""
Local Image Generator — Pure PIL/Pillow canvas rendering.
Zero API calls. Zero cost. Zero latency.

Generates cover images, banners, and text cards entirely offline.
License: AGPL-3.0
"""

from PIL import Image, ImageDraw, ImageFont
from math import sqrt
import os


# ── Font Discovery ────────────────────────────────────────────

def _find_font():
    """Find a suitable CJK-capable font across platforms.
    Prefers Noto Sans SC (SIL Open Font License)."""
    candidates = [
        # Windows
        "/mnt/c/Windows/Fonts/NotoSansSC-VF.ttf",
        # Linux
        "/usr/share/fonts/opentype/noto/NotoSansSC-VF.ttf",
        "/usr/share/fonts/noto-cjk/NotoSansSC-VF.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansSC-VF.ttf",
        # macOS
        "/System/Library/Fonts/NotoSansSC-VF.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    # Fallback: search common font directories
    import glob
    for pattern in [
        "/usr/share/fonts/**/NotoSans*SC*.ttf",
        "/mnt/c/Windows/Fonts/NotoSans*SC*.ttf",
    ]:
        matches = glob.glob(pattern, recursive=True)
        if matches:
            return matches[0]
    return None


FONT_PATH = _find_font()

if FONT_PATH is None:
    import sys
    print(
        "WARNING: Noto Sans SC not found. "
        "Install it or set FONT_PATH environment variable.",
        file=sys.stderr,
    )


# ── Color Schemes ─────────────────────────────────────────────

SCHEMES = {
    "deep_purple": {
        "bg": "#0a0a14",
        "glow": (30, 25, 60),
        "line": (200, 180, 255),
        "title": (245, 242, 255),
        "title_shadow": (30, 25, 50),
        "subtitle": (200, 195, 220),
        "subtitle_shadow": (25, 22, 45),
        "brand": (80, 75, 110),
        "tag": (100, 90, 140),
    },
    "tech_blue": {
        "bg": "#060d1a",
        "glow": (20, 40, 80),
        "line": (100, 180, 255),
        "title": (230, 240, 255),
        "title_shadow": (20, 30, 60),
        "subtitle": (180, 210, 240),
        "subtitle_shadow": (15, 25, 50),
        "brand": (70, 90, 130),
        "tag": (80, 120, 180),
    },
    "warm_dark": {
        "bg": "#0f0c08",
        "glow": (50, 35, 20),
        "line": (220, 180, 120),
        "title": (255, 245, 230),
        "title_shadow": (40, 30, 15),
        "subtitle": (220, 200, 170),
        "subtitle_shadow": (30, 22, 12),
        "brand": (100, 80, 60),
        "tag": (140, 110, 70),
    },
}


# ── Generator Class ───────────────────────────────────────────

class CoverGenerator:
    """Generate cover images with PIL/Pillow.

    Parameters
    ----------
    template : str
        "template_a" for cinematic cover, "template_b" for tech-style.
    size : tuple
        (width, height) in pixels.
    scheme : str
        Color scheme key from SCHEMES dict.
    """

    def __init__(self, template="template_a", size=(1920, 1080), scheme="deep_purple"):
        self.W, self.H = size
        self.scheme = SCHEMES.get(scheme, SCHEMES["deep_purple"])
        self.template = template
        self._title = ""
        self._subtitle = ""
        self._brand = ""

        if FONT_PATH is None:
            raise RuntimeError("Noto Sans SC font not found. Install it first.")

    def set_title(self, text):
        self._title = text

    def set_subtitle(self, text):
        self._subtitle = text

    def set_brand(self, text):
        self._brand = text

    def render(self):
        if self.template == "template_a":
            return self._render_template_a()
        elif self.template == "template_b":
            return self._render_template_b()
        else:
            raise ValueError(f"Unknown template: {self.template}")

    def save(self, path):
        img = self.render()
        img.save(path)
        return path

    # ── Template A: Cinematic Cover ──

    def _render_template_a(self):
        s = self.scheme
        cx, cy = self.W // 2, self.H // 2

        img = Image.new("RGB", (self.W, self.H), s["bg"])
        draw = ImageDraw.Draw(img, "RGBA")

        # Radial glow background
        for r in range(900, 0, -2):
            a = int((r / 900) * 18)
            draw.ellipse(
                [cx - r, cy - r, cx + r, cy + r],
                fill=(*s["glow"], a),
            )

        # Decorative horizontal lines
        draw.rectangle([cx - 300, 280, cx + 300, 281], fill=(*s["line"], 120))
        draw.rectangle([cx - 200, 780, cx + 200, 783], fill=(*s["line"], 180))

        title = self._title or "TITLE"
        subtitle = self._subtitle or "SUBTITLE"
        brand = self._brand or "YOUR BRAND"

        # Main title
        font_title = ImageFont.truetype(FONT_PATH, 160)
        bb = draw.textbbox((0, 0), title, font=font_title)
        x = (self.W - bb[2] + bb[0]) // 2
        draw.text((x + 2, 382), title, font=font_title, fill=(*s["title_shadow"], 255))
        draw.text((x, 380), title, font=font_title, fill=(*s["title"], 255))

        # Subtitle
        font_sub = ImageFont.truetype(FONT_PATH, 64)
        bb = draw.textbbox((0, 0), subtitle, font=font_sub)
        x = (self.W - bb[2] + bb[0]) // 2
        draw.text((x + 1, 601), subtitle, font=font_sub, fill=(*s["subtitle_shadow"], 255))
        draw.text((x, 600), subtitle, font=font_sub, fill=(*s["subtitle"], 255))

        # Bottom brand line
        font_tag = ImageFont.truetype(FONT_PATH, 28)
        bb = draw.textbbox((0, 0), brand, font=font_tag)
        draw.text(
            ((self.W - bb[2] + bb[0]) // 2, 840),
            brand,
            font=font_tag,
            fill=(*s["brand"], 255),
        )

        return img

    # ── Template B: Tech-Style Cover ──

    def _render_template_b(self):
        s = self.scheme
        img = Image.new("RGB", (self.W, self.H), s["bg"])
        draw = ImageDraw.Draw(img, "RGBA")

        # Grid background
        for y in range(0, self.H, 40):
            draw.line([(0, y), (self.W, y)], fill=(*s["glow"], 12), width=1)
        for x in range(0, self.W, 60):
            draw.line([(x, 0), (x, self.H)], fill=(*s["glow"], 8), width=1)

        title = self._title or "TECH WEEKLY"
        font_main = ImageFont.truetype(FONT_PATH, 140)
        bb = draw.textbbox((0, 0), title, font=font_main)
        x = (self.W - bb[2] + bb[0]) // 2
        y = self.H // 2 - 70

        # Neon glow text (layered offsets)
        for offset in [3, 2, 1]:
            draw.text(
                (x - offset, y - offset), title, font=font_main,
                fill=(*s["line"], 40),
            )
        draw.text((x, y), title, font=font_main, fill=(*s["title"], 255))

        # Four-corner tech frames
        # Top-left
        draw.rectangle([60, 60, 120, 64], fill=(*s["line"], 200))
        draw.rectangle([60, 60, 64, 120], fill=(*s["line"], 200))
        # Top-right
        draw.rectangle([self.W - 120, 60, self.W - 60, 64], fill=(*s["line"], 200))
        draw.rectangle([self.W - 64, 60, self.W - 60, 120], fill=(*s["line"], 200))
        # Bottom-left
        draw.rectangle([60, self.H - 64, 120, self.H - 60], fill=(*s["line"], 200))
        draw.rectangle([60, self.H - 120, 64, self.H - 60], fill=(*s["line"], 200))
        # Bottom-right
        draw.rectangle(
            [self.W - 120, self.H - 64, self.W - 60, self.H - 60],
            fill=(*s["line"], 200),
        )
        draw.rectangle(
            [self.W - 64, self.H - 120, self.W - 60, self.H - 60],
            fill=(*s["line"], 200),
        )

        return img


# ── CLI ───────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Local Image Generator")
    parser.add_argument(
        "--template", default="template_a",
        choices=["template_a", "template_b"],
    )
    parser.add_argument("--title", default="OPEN SOURCE PROJECT")
    parser.add_argument("--subtitle", default="PIL Local Render")
    parser.add_argument("--brand", default="OPENSOURCE DEMO")
    parser.add_argument(
        "--scheme", default="deep_purple",
        choices=list(SCHEMES.keys()),
    )
    parser.add_argument("--size", default="1920x1080")
    parser.add_argument("--output", default="output.png")

    args = parser.parse_args()
    w, h = map(int, args.size.split("x"))

    gen = CoverGenerator(template=args.template, size=(w, h), scheme=args.scheme)
    gen.set_title(args.title)
    gen.set_subtitle(args.subtitle)
    gen.set_brand(args.brand)
    path = gen.save(args.output)
    print(f"Generated: {path}")
