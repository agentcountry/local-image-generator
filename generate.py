#!/usr/bin/env python3
"""
Quick-start demo — generates sample cover images.
Run `python generate.py` to see it in action.
"""

from generator import CoverGenerator

# Template A: Cinematic cover
gen = CoverGenerator("template_a", scheme="deep_purple")
gen.set_title("OPEN SOURCE PROJECT")
gen.set_subtitle("PIL Local Render")
gen.set_brand("OPENSOURCE DEMO  |  Local Image Generator")
gen.save("sample_cover.png")
print("Done: sample_cover.png")

# Template B: Tech-style cover
gen2 = CoverGenerator("template_b", scheme="tech_blue")
gen2.set_title("TECH WEEKLY")
gen2.save("sample_tech.png")
print("Done: sample_tech.png")
