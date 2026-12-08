"""Assemble self-contained HTML from article_text.md + figure PNGs.
Replaces [[FIG:filename|caption]] markers with base64-embedded images.
"""

import base64
import re
from pathlib import Path

BASE = Path(
    r"C:\Users\Yikuan Yan\Github\Claude-Routines\deep-articles\day-006-wet-hair\derivation"
)
ARTICLE_MD = BASE / "article_text.md"
FIGURES_DIR = BASE / "figures"
OUT_HTML = BASE / "article.html"

# Read article text
text = ARTICLE_MD.read_text(encoding="utf-8")

# Replace figure markers
FIG_PATTERN = re.compile(r"\[\[FIG:([^|\]]+)\|([^\]]+)\]\]")


def replace_fig(match):
    fname = match.group(1).strip()
    caption = match.group(2).strip()
    fpath = FIGURES_DIR / fname
    if not fpath.exists():
        return f"<div class='figure-error'>Missing figure: {fname}</div>"
    data = fpath.read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    return (
        '<div class="figure-container">'
        f'<img src="data:image/png;base64,{b64}" alt="{fname}"/>'
        f'<div class="figure-caption">{caption}</div>'
        "</div>"
    )


body = FIG_PATTERN.sub(replace_fig, text)


# Convert markdown to HTML (light-weight: headers, paragraphs, bold, code)
def md_to_html(s):
    # Process line-by-line, preserve math blocks
    lines = s.split("\n")
    out = []
    in_math = False
    in_paragraph = False
    in_table = False
    table_rows = []

    def flush_table():
        nonlocal in_table, table_rows
        if not table_rows:
            in_table = False
            return
        # First row is header, second is separator, rest are data
        header = table_rows[0]
        data_rows = table_rows[2:] if len(table_rows) > 2 else []
        h_html = (
            "<thead><tr>" + "".join(f"<th>{c}</th>" for c in header) + "</tr></thead>"
        )
        b_html = "<tbody>"
        for row in data_rows:
            b_html += "<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>"
        b_html += "</tbody>"
        out.append(f'<table class="data-table">{h_html}{b_html}</table>')
        table_rows = []
        in_table = False

    def flush_para():
        nonlocal in_paragraph
        if in_paragraph:
            out.append("</p>")
            in_paragraph = False

    for line in lines:
        stripped = line.strip()
        # Detect math block delimiters
        if stripped.startswith("$$") and not in_math:
            flush_para()
            in_math = True
            out.append(line)
            continue
        if in_math:
            out.append(line)
            if "$$" in stripped:
                in_math = False
            continue
        # Tables: lines starting with | and containing |
        if stripped.startswith("|") and "|" in stripped[1:]:
            if not in_table:
                flush_para()
                in_table = True
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            table_rows.append(cells)
            continue
        elif in_table:
            flush_table()
        # Headers
        if stripped.startswith("# "):
            flush_para()
            out.append(f"<h1>{stripped[2:].strip()}</h1>")
        elif stripped.startswith("## "):
            flush_para()
            out.append(f"<h2>{stripped[3:].strip()}</h2>")
        elif stripped.startswith("### "):
            flush_para()
            out.append(f"<h3>{stripped[4:].strip()}</h3>")
        elif stripped.startswith("---"):
            flush_para()
            out.append("<hr/>")
        elif stripped == "":
            flush_para()
        elif stripped.startswith("<div"):
            flush_para()
            out.append(line)
        elif re.match(r"^\d+\.\s", stripped):
            flush_para()
            out.append(f"<p>{line}</p>")
        elif stripped.startswith("- "):
            flush_para()
            out.append(f"<p>{line}</p>")
        else:
            if not in_paragraph:
                out.append("<p>")
                in_paragraph = True
            # Inline formatting: bold **text**
            processed = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", line)
            out.append(processed)

    flush_para()
    flush_table()
    return "\n".join(out)


body_html = md_to_html(body)

# Full HTML template
html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>为什么湿了的头发会粘在一起？ — Day 6 深度推导</title>
<script>
MathJax = {{
  tex: {{
    inlineMath: [['$', '$']],
    displayMath: [['$$', '$$']],
    tags: 'ams',
    macros: {{
      pmb: ["{{\\\\boldsymbol{{#1}}}}", 1]
    }}
  }}
}};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js" async></script>
<style>
  body {{
    max-width: 820px;
    margin: 40px auto;
    padding: 0 24px;
    font-family: "Noto Serif SC", "Source Han Serif CN", "Songti SC",
                 "PingFang SC", "Microsoft YaHei", serif;
    font-size: 17.5px;
    line-height: 1.85;
    color: #1a1a1a;
    background: #fdfdfb;
  }}
  h1 {{
    font-size: 28px;
    text-align: center;
    margin: 40px 0 30px 0;
    font-weight: 700;
    letter-spacing: 0.5px;
    border-bottom: 2px solid #333;
    padding-bottom: 14px;
  }}
  h2 {{
    font-size: 22px;
    margin: 36px 0 16px 0;
    font-weight: 600;
    color: #1a1a1a;
    border-left: 4px solid #2c5aa0;
    padding-left: 12px;
  }}
  h3 {{
    font-size: 18px;
    margin: 28px 0 12px 0;
    font-weight: 600;
    color: #2c5aa0;
  }}
  p {{ margin: 12px 0; }}
  strong {{ color: #1a1a1a; font-weight: 700; }}
  .figure-container {{
    text-align: center;
    margin: 32px 0;
  }}
  .figure-container img {{
    max-width: 100%;
    height: auto;
    border: 1px solid #ddd;
    border-radius: 4px;
  }}
  .figure-caption {{
    font-size: 14px;
    color: #555;
    margin-top: 10px;
    text-align: center;
    line-height: 1.5;
    padding: 0 20px;
  }}
  .boxed-equation {{
    border: 2px solid #333;
    padding: 12px 20px;
    margin: 20px auto;
    display: inline-block;
    background: #fafafa;
  }}
  .data-table {{
    border-collapse: collapse;
    margin: 20px auto;
    font-size: 14.5px;
    width: 100%;
  }}
  .data-table th, .data-table td {{
    border: 1px solid #999;
    padding: 8px 14px;
    text-align: center;
  }}
  .data-table thead {{
    background: #e8f0fe;
    font-weight: 600;
  }}
  hr {{
    border: none;
    border-top: 1px solid #ccc;
    margin: 30px 0;
  }}
  code {{
    background: #f4f4f4;
    padding: 1px 4px;
    border-radius: 3px;
    font-family: "Consolas", "Monaco", monospace;
    font-size: 0.92em;
  }}
  mjx-container[display="true"] {{
    margin: 14px 0 !important;
  }}
  @media (max-width: 600px) {{
    body {{ font-size: 16px; padding: 0 16px; }}
    h1 {{ font-size: 22px; }}
    h2 {{ font-size: 19px; }}
    h3 {{ font-size: 16.5px; }}
  }}
</style>
</head>
<body>
{body_html}
</body>
</html>
"""

OUT_HTML.write_text(html, encoding="utf-8")
print(f"Wrote {OUT_HTML} ({len(html) / 1024:.1f} KB)")
