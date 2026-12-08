"""
Build self-contained HTML from article.md with base64-embedded figures.
Output: article.html
"""

import base64
import re
from pathlib import Path
import markdown

HERE = Path(__file__).parent
MD = HERE / "article.md"
OUT = HERE / "article.html"
FIG_DIR = HERE / "figures"

# Map of figure placeholders in article.md to actual files
FIG_MAP = {
    "图 1": "fig1_geometry.png",
    "图 2": "fig2_taumix_vs_Pe.png",
    "图 3": "fig3_systems_comparison.png",
    "图 4": "fig4_regime_phase_diagram.png",
    "图 5": "fig5_experiment_setup.png",
}

FIG_CAPTIONS = {
    "fig1_geometry.png": "图 1 三种 stirring 几何对照：(a) 咖啡杯湍流；(b) Heller-Couette integrable 层流；(c) baker's map 指数拉细示意。",
    "fig2_taumix_vs_Pe.png": "图 2 混合时间 vs Péclet 数（log-log）。纯扩散 τ∝Pe（灰虚线）vs 搅拌 τ∝ln(Pe)（蓝/红实线）。咖啡杯在 Pe=6×10⁶ 处，搅拌相比扩散节省 ~5×10³ 倍时间。",
    "fig3_systems_comparison.png": "图 3 不同物理场景下的混合 / 扩散时间对照。咖啡（搅拌）≈ 2 秒；咖啡（仅扩散）≈ 10 天；牛奶脂肪球扩散需要百年量级。",
    "fig4_regime_phase_diagram.png": "图 4 Stirring / Mixing 相图：Re × Sc 平面上的三个 regime。蓝区 (a) integrable laminar，橙区 (b) chaotic laminar（Aref blinking vortex），红区 (c) turbulent。咖啡处于 turbulent 区。",
    "fig5_experiment_setup.png": "图 5 Heller-style 桌面 Couette 反演实验装置（左：侧视）与染料丝三态演化（右：初始 → 搅 4 圈均匀 → 反搅 4 圈复现，残留 blur 约 1-4%）。",
}


def embed_figure(filename):
    """Return data-URI img tag for a figure file."""
    fp = FIG_DIR / filename
    data = base64.b64encode(fp.read_bytes()).decode("ascii")
    cap = FIG_CAPTIONS.get(filename, "")
    return (
        f'<div class="figure-container">\n'
        f'  <img src="data:image/png;base64,{data}" alt="{filename}">\n'
        f'  <div class="figure-caption">{cap}</div>\n'
        f"</div>"
    )


def replace_figure_placeholders(text):
    """Replace 【插入图 N：...】 with embedded figure HTML."""

    def sub(m):
        label = m.group(1).strip()
        # Match e.g. "图 1" or "图 5"
        for key, fname in FIG_MAP.items():
            if key in label:
                return embed_figure(fname)
        return f"<!-- unrecognised figure placeholder: {label} -->"

    return re.sub(r"【插入(图[^】]*)】", sub, text)


def build():
    md_text = MD.read_text(encoding="utf-8")
    md_text = replace_figure_placeholders(md_text)

    # Render markdown (extensions: tables, fenced code, math passthrough via 'extra')
    html_body = markdown.markdown(
        md_text,
        extensions=["extra", "tables", "sane_lists"],
        output_format="html5",
    )

    title = "为什么搅拌咖啡里的奶很容易，但反搅几乎不可能？"

    template = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<script>
MathJax = {{
  tex: {{
    inlineMath: [['$', '$']],
    displayMath: [['$$', '$$']],
    processEscapes: true,
    tags: 'ams'
  }}
}};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js" async></script>
<style>
  body {{
    max-width: 820px;
    margin: 40px auto;
    padding: 0 20px;
    font-family: "Noto Serif SC", "Source Han Serif CN", "Songti SC", "STZhongsong", serif;
    font-size: 18px;
    line-height: 1.85;
    color: #1a1a1a;
    background: #fff;
  }}
  h1 {{
    font-size: 28px;
    text-align: center;
    margin: 20px 0 30px 0;
    font-weight: 700;
    line-height: 1.4;
  }}
  h2 {{
    font-size: 22px;
    color: #2c5aa0;
    border-bottom: 2px solid #2c5aa0;
    padding-bottom: 6px;
    margin-top: 50px;
    margin-bottom: 16px;
  }}
  h3 {{
    font-size: 18px;
    color: #34495e;
    margin-top: 30px;
    margin-bottom: 10px;
  }}
  p {{
    margin: 14px 0;
    text-align: justify;
  }}
  hr {{
    border: none;
    border-top: 1px solid #ccc;
    margin: 40px 0;
  }}
  blockquote {{
    border-left: 4px solid #999;
    padding-left: 16px;
    color: #555;
    margin: 16px 0;
    font-style: italic;
  }}
  table {{
    border-collapse: collapse;
    margin: 20px auto;
    font-size: 15px;
  }}
  th, td {{
    border: 1px solid #999;
    padding: 6px 12px;
    text-align: left;
  }}
  th {{
    background: #f0f4fa;
    font-weight: 700;
  }}
  .figure-container {{
    text-align: center;
    margin: 30px 0;
  }}
  .figure-container img {{
    max-width: 100%;
    height: auto;
    border: 1px solid #eee;
    border-radius: 4px;
  }}
  .figure-caption {{
    font-size: 14px;
    color: #555;
    margin-top: 8px;
    text-align: center;
    line-height: 1.5;
  }}
  code {{
    background: #f4f4f4;
    padding: 1px 5px;
    border-radius: 3px;
    font-family: "Consolas", "Monaco", monospace;
    font-size: 90%;
  }}
  ol, ul {{
    margin: 12px 0;
    padding-left: 26px;
  }}
  li {{
    margin: 6px 0;
  }}
  @media (max-width: 600px) {{
    body {{ font-size: 16px; padding: 0 15px; }}
    h1 {{ font-size: 22px; }}
    h2 {{ font-size: 19px; }}
  }}
</style>
</head>
<body>
{html_body}
</body>
</html>
"""
    OUT.write_text(template, encoding="utf-8")
    print(f"wrote {OUT}  ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build()
