"""Fig 4: Derivation flow chart for wet-hair clumping.
Shows the logical chain from Young-Laplace + Young eq + bending elasticity + Plateau-Rayleigh
=> single-bridge force => bundle scaling N* ~ (L^2 / w L_BC)^(2/3).
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"
plt.rcParams.update({"font.size": 11})

fig, ax = plt.subplots(figsize=(13, 8))
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.axis("off")


def box(
    x, y, w, h, text, color="#cfe2f3", edge="#1f4e79", fontsize=11, weight="normal"
):
    p = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.08,rounding_size=0.15",
        facecolor=color,
        edgecolor=edge,
        lw=1.5,
    )
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fontsize, weight=weight)


def arrow(x1, y1, x2, y2, label="", offx=0.2, offy=0):
    a = FancyArrowPatch(
        (x1, y1),
        (x2, y2),
        arrowstyle="->",
        mutation_scale=18,
        color="black",
        lw=1.3,
    )
    ax.add_patch(a)
    if label:
        ax.text(
            (x1 + x2) / 2 + offx,
            (y1 + y2) / 2 + offy,
            label,
            fontsize=9,
            color="#555",
            style="italic",
        )


# Layer: 3 input pillars + 1 stability check + 2 outputs
# Row 1 (top): input principles
box(
    2.0,
    9.0,
    3.4,
    1.0,
    "Young-Laplace\n" + r"$\Delta P = \gamma(1/R_1+1/R_2)$",
    color="#e8f0fe",
    fontsize=10,
)
box(
    7.0,
    9.0,
    3.4,
    1.0,
    "Young 方程\n" + r"$\gamma_{SV}=\gamma_{SL}+\gamma\cos\theta$",
    color="#e8f0fe",
    fontsize=10,
)
box(
    12.0,
    9.0,
    3.4,
    1.0,
    "Euler-Bernoulli 弯曲\n" + r"$U_{el} \sim B \delta^2/L^3$",
    color="#e8f0fe",
    fontsize=10,
)

# Row 2: single-bridge geometry (left two combine)
box(
    4.5,
    7.0,
    4.5,
    1.0,
    r"两圆柱液桥曲率: $r_m\approx d/(2\cos\theta)$"
    + "\n"
    + r"$\Delta P\approx 2\gamma\cos\theta/d$",
    color="#cfe2f3",
    fontsize=10,
)
arrow(2.0, 8.5, 4.0, 7.5)
arrow(7.0, 8.5, 5.0, 7.5)

# Plateau-Rayleigh stability (right side)
box(
    12.0,
    7.0,
    3.6,
    1.0,
    "Plateau–Rayleigh\n" + r"$\lambda_c=2\pi r_m$ → pendular pearls",
    color="#fff2cc",
    fontsize=10,
)

# Row 3: single-bridge force
box(
    4.5,
    5.0,
    4.5,
    1.0,
    r"单液桥力 $F\approx 2\gamma R L_b\cos\theta/d$" + "\n" + "(per pendular ring)",
    color="#cfe2f3",
    fontsize=10,
)
arrow(4.5, 6.5, 4.5, 5.5)
arrow(11.5, 6.5, 5.7, 5.5)

# Row 3 right: elastocapillary length
box(
    11.5,
    5.0,
    4.0,
    1.0,
    r"弹性毛细长度" + "\n" + r"$L_{BC}=\sqrt{Er^3/\gamma}$",
    color="#cfe2f3",
    fontsize=10,
)
arrow(12.0, 8.5, 11.5, 5.5)

# Row 4: energy balance for bundle
box(
    8.0,
    3.0,
    7.0,
    1.2,
    "能量平衡 (Bico-Roman-Boudaoud 2004):\n"
    r"$N^3 B w^2 / L_d^3 \sim \gamma N L_d$  →  $L_d^4 \sim N^3 w^2 L_{BC}^2$",
    color="#d5e8d4",
    fontsize=10,
)
arrow(4.5, 4.5, 7.0, 3.6)
arrow(11.5, 4.5, 9.0, 3.6)

# Final result
box(
    8.0,
    1.0,
    7.0,
    1.2,
    "最大簇尺寸\n" + r"$N^* \sim (L^2/(w\,L_{BC}))^{2/3}$" + "\n"
    r"人发: $L=20$ cm, $L_{BC}=4.8$ cm → $N^* \approx 30$–$170$",
    color="#f4cccc",
    edge="#990000",
    fontsize=11,
    weight="bold",
)
arrow(8.0, 2.4, 8.0, 1.6)

# Title
ax.text(7, 9.85, "图 4：湿发结簇的推导链", ha="center", fontsize=14, weight="bold")

plt.tight_layout()
plt.savefig(
    r"C:\Users\Yikuan Yan\Github\Claude-Routines\deep-articles\day-006-wet-hair\derivation\figures\fig4_flowchart.png",
    dpi=250,
    bbox_inches="tight",
)
plt.close()
print("Fig 4 saved.")
