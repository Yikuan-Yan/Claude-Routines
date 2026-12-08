"""Generate a PDF archive that bundles XHS article + figures + meta.

Pages:
  1. Title page
  2-N. XHS article (verbal-formula version)
  Then figures (1 per page or 2 per page depending on size)
  Then meta + summary + reference list
  Then a final page pointing at the derivation long-form (HTML/MD).

Chinese font: SimHei (Windows). Falls back to Helvetica for ASCII.
"""

from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak,
    Table,
    TableStyle,
)
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

BASE = Path(
    r"C:\Users\Yikuan Yan\Github\Claude-Routines\deep-articles\day-006-wet-hair"
)
XHS_DIR = BASE / "xhs"
DERIV_DIR = BASE / "derivation"
OUT_PDF = XHS_DIR / "wet_hair_content_package.pdf"

# Register Chinese font
try:
    pdfmetrics.registerFont(TTFont("SimHei", "C:/Windows/Fonts/simhei.ttf"))
    pdfmetrics.registerFont(TTFont("SimSun", "C:/Windows/Fonts/simsun.ttc"))
    CN_FONT = "SimHei"
    CN_SERIF = "SimSun"
except Exception as e:
    print(f"font registration warning: {e}")
    CN_FONT = "Helvetica"
    CN_SERIF = "Helvetica"

# Styles
ss = getSampleStyleSheet()
title_style = ParagraphStyle(
    "title",
    parent=ss["Title"],
    fontName=CN_FONT,
    fontSize=20,
    leading=26,
    alignment=1,
    textColor=colors.HexColor("#1a1a1a"),
    spaceAfter=18,
)
h1_style = ParagraphStyle(
    "h1",
    parent=ss["Heading1"],
    fontName=CN_FONT,
    fontSize=16,
    leading=20,
    textColor=colors.HexColor("#1f4e79"),
    spaceBefore=14,
    spaceAfter=8,
)
h2_style = ParagraphStyle(
    "h2",
    parent=ss["Heading2"],
    fontName=CN_FONT,
    fontSize=13,
    leading=17,
    textColor=colors.HexColor("#2c5aa0"),
    spaceBefore=10,
    spaceAfter=6,
)
body_style = ParagraphStyle(
    "body",
    parent=ss["BodyText"],
    fontName=CN_SERIF,
    fontSize=10.5,
    leading=17,
    alignment=0,
    textColor=colors.HexColor("#1a1a1a"),
    firstLineIndent=0,
    spaceAfter=6,
)
caption_style = ParagraphStyle(
    "caption",
    parent=ss["BodyText"],
    fontName=CN_SERIF,
    fontSize=9,
    leading=12,
    alignment=1,
    textColor=colors.HexColor("#555555"),
    spaceAfter=12,
)
meta_style = ParagraphStyle(
    "meta",
    parent=ss["BodyText"],
    fontName=CN_SERIF,
    fontSize=9,
    leading=13,
    textColor=colors.HexColor("#666666"),
)

# Build story
story = []

# Title page
story.append(Spacer(1, 4 * cm))
story.append(Paragraph("为什么湿了的头发会粘在一起？", title_style))
story.append(Paragraph("Day 6 · Soft matter / Capillarity", h2_style))
story.append(Spacer(1, 1 * cm))
story.append(
    Paragraph(
        "phys-phenom-everyday × Ideal Fluid<br/>内容包 (Content Package) · 推文 + 配图 + 元数据",
        body_style,
    )
)
story.append(Spacer(1, 4 * cm))
story.append(Paragraph("2026-05-26", meta_style))
story.append(
    Paragraph(
        "本文件包含小红书短文（verbal formula 版）、5 张配图、标题候选、封面推荐、"
        "公众号大纲与参考资料。完整推导（含变分 Young-Laplace、Plateau-Rayleigh、"
        "Bico 能量平衡）见 derivation/article.html。",
        meta_style,
    )
)
story.append(PageBreak())

# Cover hero figure
story.append(Paragraph("封面（推荐 XHS 缩略图）", h1_style))
hero_path = XHS_DIR / "figures" / "hero_clumping_3x4.png"
if hero_path.exists():
    story.append(Image(str(hero_path), width=10 * cm, height=13.3 * cm))
    story.append(
        Paragraph(
            "N = 24 纤维的 Bico-Roman-Boudaoud 几何，pendular pearls 沿束轴排列。",
            caption_style,
        )
    )
story.append(PageBreak())

# XHS article
story.append(Paragraph("一、小红书长文（verbal formula）", h1_style))
article_md = (XHS_DIR / "xhs_article.md").read_text(encoding="utf-8")
# Skip the title since we already have it
lines = article_md.split("\n")
for line in lines:
    stripped = line.strip()
    if not stripped:
        story.append(Spacer(1, 4))
        continue
    if stripped.startswith("# "):
        # already have title
        continue
    if stripped.startswith("## "):
        continue  # section markers (## with no text)
    if stripped.startswith("【插入图片"):
        story.append(
            Paragraph(
                f"<font color='#999'><i>{stripped}</i></font>",
                body_style,
            )
        )
        continue
    if stripped.startswith("---"):
        story.append(Spacer(1, 6))
        continue
    if stripped.startswith("#"):
        # tags line
        story.append(
            Paragraph(
                f"<font color='#888' size='8'>{stripped}</font>",
                body_style,
            )
        )
        continue
    # Escape XML-special chars
    text = stripped.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # Bold **x**
    import re

    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    story.append(Paragraph(text, body_style))

story.append(PageBreak())

# Figures gallery (all 4 derivation figures + hero 1:1)
story.append(
    Paragraph("二、配图清单（4 张推导图 + 1 张 hero + 4 张参考真实图）", h1_style)
)

figures = [
    (
        DERIV_DIR / "figures" / "fig1_geometry.png",
        "图 1 — 两圆柱液桥几何：端面剖面 + 沿轴向 pendular pearls",
    ),
    (
        DERIV_DIR / "figures" / "fig2_pressure_force.png",
        "图 2 — Laplace 压差与单液桥力 vs 间隙 d/R 的对数图",
    ),
    (
        DERIV_DIR / "figures" / "fig3_phase_diagram.png",
        "图 3 — 簇尺寸标度 N* ~ (L²/(w L_BC))^(2/3) + 多材料 L_BC 对比",
    ),
    (
        DERIV_DIR / "figures" / "fig4_flowchart.png",
        "图 4 — 推导流程图：从三个独立物理输入到 N* 标度律",
    ),
    (
        XHS_DIR / "figures" / "hero_clumping_1x1.png",
        "Hero — 弹性毛细聚束的可视化（N=24 纤维，1:1 版）",
    ),
    (
        XHS_DIR / "figures" / "references" / "ref1_wet_hair.jpg",
        "参考 1 — 浴后湿发现场。Wikimedia Commons, CC-BY-2.0.",
    ),
    (
        XHS_DIR / "figures" / "references" / "ref2_paintbrushes.jpg",
        "参考 2 — 画笔毛尖被加工时浸液聚成尖头，物理与湿发同源。Wikimedia Commons, CC-BY-SA-4.0.",
    ),
    (
        XHS_DIR / "figures" / "references" / "ref3_micropillar_bundling.jpg",
        "参考 3 — PDMS 微柱阵列在水滴下聚束的 confocal 实验。Wei & Roman, Langmuir 36 (2020), DOI: 10.1021/acs.langmuir.0c02147.",
    ),
    (
        XHS_DIR / "figures" / "references" / "ref4_2D_model_schematic.jpg",
        "参考 4 — 与本文 fig 1 同结构的 2D 几何模型（meniscus 半径 R、接触角 θ、间距 w）。同上文献。",
    ),
]

for fpath, cap in figures:
    if fpath.exists():
        story.append(
            Image(str(fpath), width=15 * cm, height=15 * cm * 0.7, kind="proportional")
        )
        story.append(Paragraph(cap, caption_style))
        story.append(Spacer(1, 4))

story.append(PageBreak())

# Meta: titles, summary, cover, WeChat outline
story.append(Paragraph("三、元数据", h1_style))

story.append(Paragraph("3.1 小红书帖子摘要（贴在图片下方，~190 字）", h2_style))
story.append(
    Paragraph(
        "为什么湿头发会粘在一起？粘度无关、水量无关——决定一切的是一个叫"
        "&#8220;弹性毛细长度 L_BC&#8221;的尺度，对头发它正好是 4.8 cm。"
        "头发长 20 cm，恰好是 L_BC 的 4 倍——刚刚跨过那条线，capillary 能赢，"
        "弹性又没输得太惨，所以你看到的湿发束是十几到三十根一组的中等簇。"
        "AI 模拟 + 完整物理推导。下期讲：树怎么把水送上几十米？"
        "评论区点菜下一个 phys-phenom-everyday 题目。",
        body_style,
    )
)
story.append(Spacer(1, 4))
story.append(
    Paragraph(
        "<font size='8' color='#888'>"
        "#物理 #软物质 #毛细现象 #Elastocapillary #弹性毛细 #日常物理 "
        "#小红书科普 #Oxford物理 #理想流体"
        "</font>",
        body_style,
    )
)

story.append(Paragraph("3.2 标题候选（推荐顺序）", h2_style))
titles = [
    "★ 为什么湿头发会粘在一起？答案是 4.8 厘米（推荐）",
    "我推了一遍湿头发的物理，发现它的长度刚好踩在结块阈值",
    "头发湿了为什么粘在一起？粘度无关、水量无关——只关一个数",
    "Nature 2004 那篇湿头发论文，我把它代到自己头发上算了一遍",
    "5 厘米：决定头发湿了能不能结成束的关键尺度",
]
for t in titles:
    story.append(Paragraph(f"· {t}", body_style))

story.append(Paragraph("3.3 封面推荐", h2_style))
story.append(
    Paragraph(
        "<b>推荐封面：hero_clumping_3x4.png（XHS 3:4 竖版）</b>。"
        "理由：fanning 视觉冲击 + pendular pearls 物理可读 + 蓝白色调专业 + "
        "缩略图 200×200 仍能识别。备选 fig3_phase_diagram.png（如要走"
        "&#8220;一图看完结论&#8221;路线）。",
        body_style,
    )
)

story.append(Paragraph("3.4 公众号大纲", h2_style))
story.append(
    Paragraph(
        "直接复用 derivation/article.html（已含完整推导 + 4 张图 base64 内嵌，1.3 MB）。"
        "导入公众号后台：封面用 hero_clumping_3x4.png + 导语用 XHS 摘要前 100 字 + "
        "正文 ~7600 字含完整 LaTeX 公式 + 文末预告 Day 7。",
        body_style,
    )
)

story.append(Paragraph("3.5 下期题目预告", h2_style))
story.append(
    Paragraph(
        "<b>Day 7：为什么树能把水送到几十米高？</b> 同一个 Young-Laplace 方程，"
        "几何从&#8220;两根头发的间隙&#8221;换成&#8220;单根竖直木质部导管&#8221;，"
        "对手从弹性变成重力，从 capillary clumping 切到 capillary rise 与 "
        "cohesion-tension 理论。",
        body_style,
    )
)

story.append(PageBreak())

# References & next steps
story.append(Paragraph("四、技术细节与延伸", h1_style))

story.append(Paragraph("4.1 核心公式与数字（速查）", h2_style))
data = [
    ["量", "公式", "人发数值"],
    ["弹性毛细长度", "L_BC = sqrt(E r^3 / γ)", "4.82 cm"],
    ["Laplace 压差", "ΔP = 2γ cosθ / d", "12.5 kPa"],
    ["单液桥粘合力", "F ~ 4γ cosθ sqrt(R/d) · L_b", "540 μN/mm"],
    ["簇尺寸标度", "N* = 1.21 (L²/(w L_BC))^(2/3)", "27 浴后 / 170 浸泡"],
]
tbl = Table(data, colWidths=[4 * cm, 7 * cm, 5 * cm])
tbl.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8f0fe")),
            ("FONTNAME", (0, 0), (-1, 0), CN_FONT),
            ("FONTNAME", (0, 1), (-1, -1), CN_SERIF),
            ("FONTSIZE", (0, 0), (-1, -1), 9.5),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#999")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ]
    )
)
story.append(tbl)

story.append(Paragraph("4.2 参考文献", h2_style))
refs = [
    "Bico, Roman, Moulin, Boudaoud, &#8220;Adhesion: elastocapillary coalescence "
    "in wet hair,&#8221; Nature 432, 690 (2004). DOI: 10.1038/432690a",
    "Bico, Reyssat, Roman, &#8220;Elastocapillarity: When Surface Tension Deforms "
    "Elastic Solids,&#8221; Annu. Rev. Fluid Mech. 50, 629 (2018). "
    "DOI: 10.1146/annurev-fluid-122316-050130",
    "Boudaoud, Bico, Roman, &#8220;Elastocapillary coalescence: Aggregation and "
    "fragmentation with a maximal size,&#8221; PRE 76, 060102(R) (2007).",
    "Lodge &amp; Bhushan, &#8220;Wetting properties of human hair,&#8221; "
    "J. Cosmet. Sci. 57, 219 (2006).",
    "Yang et al., &#8220;Tensile properties of single hair fibers,&#8221; "
    "Cosmetics 6, 24 (2019). DOI: 10.3390/cosmetics6020024",
    "Princen, &#8220;Capillary phenomena in assemblies of parallel cylinders,&#8221; "
    "J. Colloid Interface Sci. 30, 69 (1969).",
]
for r in refs:
    story.append(Paragraph(f"· {r}", meta_style))
    story.append(Spacer(1, 3))

story.append(Paragraph("4.3 完整推导版", h2_style))
story.append(
    Paragraph(
        "深度推导长文（含 Young-Laplace 变分推导、Young 接触角、Plateau-Rayleigh "
        "稳定性、Euler-Bernoulli 悬臂梁、Bico 能量平衡，~7600 中文字 + 76 公式 + "
        "4 张图 + 10 条假设清单 + 6 个 Checkpoint）：<br/>"
        "<font color='#1f4e79'>derivation/article.html</font>（自包含 1.3 MB）<br/>"
        "<font color='#1f4e79'>derivation/article_text.md</font>（编辑友好版 46 KB）",
        body_style,
    )
)

# Build PDF
doc = SimpleDocTemplate(
    str(OUT_PDF),
    pagesize=A4,
    leftMargin=2.2 * cm,
    rightMargin=2.2 * cm,
    topMargin=2 * cm,
    bottomMargin=2 * cm,
    title="Day 6: 湿头发为什么粘在一起 — Content Package",
    author="Ideal Fluid",
)

doc.build(story)
print(f"Wrote {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")
