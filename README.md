# Local Image Generator

> 纯本地图片生成 —— PIL/Pillow 画布 + 文字 + 装饰。零 API 调用、零成本。

[![License](https://img.shields.io/badge/license-AGPL--3.0-blue)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-green)](https://www.python.org/)

## ✨ 这是什么

一个轻量级的 Python 图片生成工具。不调任何云 API，全靠 PIL/Pillow 在本地画布上绘制。适合：

- 🎬 视频封面图（16:9 / 9:16）
- 🏷️ Banner / 横幅
- 📝 文字卡片 / 简易海报
- 🧪 需要快速出图的自动化流水线

## 🚀 快速开始

```bash
pip install Pillow
python generate.py
```

## 📐 内置模板

### 模板 A：庄重封面

深色背景 + 聚光效果 + 居中大标题 + 副标题 + 底部品牌行。

```python
from generator import CoverGenerator

gen = CoverGenerator("template_a")
gen.set_title("你的标题")
gen.set_subtitle("副标题")
gen.set_brand("YOUR BRAND")
gen.save("output.png")
```

### 模板 B：科技感封面

网格背景 + 霓虹发光文字 + 四角科技框。

```python
gen = CoverGenerator("template_b")
gen.set_title("科技周刊")
gen.save("output.png")
```

## 🎨 配色方案

内置多套配色，一键切换：

| 方案 | 主色调 | 适用场景 |
|------|--------|----------|
| `deep_purple` | 深紫黑底 + 淡紫装饰 | 默认/通用 |
| `tech_blue` | 深蓝底 + 霓虹蓝 | 科技/产品 |
| `warm_dark` | 暖黑底 + 金色装饰 | 庄重/品牌 |

## 📏 画布尺寸

| 用途 | 尺寸 | 比例 |
|------|------|:--:|
| 视频封面 | 1920×1080 | 16:9 |
| 竖版封面 | 1080×1920 | 9:16 |
| Banner | 1200×900 | 4:3 |
| 方形头像 | 800×800 | 1:1 |

## 🔤 字体

默认使用系统自带的思源黑体（Noto Sans SC，SIL 开源许可）。Linux/macOS/Windows 均原生支持或可免费安装。

## 🛠️ 装饰元素

- 渐变光晕（中心向外）
- 横线 / 圆角矩形 / 圆点
- 居中文字自动计算
- RGBA 透明度支持

## 📁 项目结构

```
local-image-generator/
├── generate.py          # 主脚本，调用示例
├── generator.py         # 核心生成器类
├── templates/           # 模板定义
│   ├── template_a.py    # 庄重封面
│   └── template_b.py    # 科技感封面
├── LICENSE              # AGPL-3.0
└── README.md            # 本文件
```

## ❓ FAQ

**Q: 为什么不用 AI 生图 API？**
A: 本地生成零延迟、零成本、不排队。适合批量自动化和不需要照片级真实感的场景。

**Q: 支持中文吗？**
A: ✅ 完全支持。思源黑体覆盖简繁中文、日文、韩文。

**Q: 能渲染 emoji 吗？**
A: ❌ PIL 渲染 emoji 会乱码。请用 Unicode 文本符号替代（★ ◆ ▲ ▼ 等）。

## 📄 许可证

AGPL-3.0 — 修改后也必须开源。

## 🙏 致谢

- [Pillow](https://python-pillow.org/) — Python Imaging Library
- [Noto Sans SC](https://fonts.google.com/noto/specimen/Noto+Sans+SC) — 开源中文字体
