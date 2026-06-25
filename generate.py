#!/usr/bin/env python3
"""
Quick-start script — generates a sample cover image.
Run `python generate.py` to see it in action.
"""

from generator import CoverGenerator

# Template A: 庄重封面
gen = CoverGenerator("template_a", scheme="deep_purple")
gen.set_title("开 源 项 目")
gen.set_subtitle("PIL 本 地 生 成")
gen.set_brand("OPENSOURCE DEMO  ·  Local Image Generator")
gen.save("sample_cover.png")
print("✅ sample_cover.png")

# Template B: 科技感封面
gen2 = CoverGenerator("template_b", scheme="tech_blue")
gen2.set_title("科 技 周 刊")
gen2.save("sample_tech.png")
print("✅ sample_tech.png")
