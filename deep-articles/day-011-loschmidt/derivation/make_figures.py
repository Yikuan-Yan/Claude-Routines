"""
Day 011 — figures for "为什么搅拌咖啡里的奶很容易，但反搅不行"
Generates 5 publication-quality figures at 250 dpi.

Run from this directory:  python make_figures.py
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle
from matplotlib.ticker import FuncFormatter


def _log10_fmt(x, pos):
    """Log-axis formatter that uses ASCII hyphen-minus, not U+2212."""
    n = int(round(np.log10(x)))
    return f"$10^{{{n}}}$"


# Global style — Chinese font + consistent sizing
plt.rcParams.update(
    {
        "font.sans-serif": ["SimHei", "Microsoft YaHei", "Arial"],
        "axes.unicode_minus": False,
        "font.size": 11,
        "axes.titlesize": 14,
        "axes.labelsize": 12,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
        "figure.dpi": 100,
        "savefig.dpi": 250,
        "savefig.bbox": "tight",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.formatter.use_mathtext": True,
        "mathtext.fontset": "dejavusans",
    }
)

BLUE = "#2c5aa0"
LBLUE = "#7ba7d9"
RED = "#c0392b"
GREY = "#666666"
LGREY = "#cccccc"
GREEN = "#27ae60"
ORANGE = "#e67e22"

OUT = "figures"


# ============================================================
# Figure 1: Geometry — coffee cup + Heller Couette + baker's map
# ============================================================
def fig1_geometry():
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.5))

    # (a) Coffee cup: top-down view with stirring + cream blob
    ax = axes[0]
    cup = Circle((0, 0), 1.0, fill=False, ec="black", lw=2)
    ax.add_patch(cup)
    # Cream blob (white) being stretched into spiral
    theta = np.linspace(0, 4 * np.pi, 200)
    r = 0.1 + 0.18 * theta / (4 * np.pi)
    x_spiral = r * np.cos(theta)
    y_spiral = r * np.sin(theta)
    ax.plot(x_spiral, y_spiral, color=LBLUE, lw=4, alpha=0.9, label="奶 lamella")
    # Spoon
    ax.plot(
        [0, 0.7 * np.cos(np.pi / 4)],
        [0, 0.7 * np.sin(np.pi / 4)],
        color=GREY,
        lw=8,
        solid_capstyle="round",
    )
    # Arrow showing stirring direction
    arr = FancyArrowPatch(
        (0.7, 0.5), (0.3, 0.85), arrowstyle="->", mutation_scale=20, color=RED, lw=2
    )
    ax.add_patch(arr)
    ax.text(0.85, 0.7, r"$U \sim 0.2$ m/s", color=RED, fontsize=11)
    ax.text(-1.1, -1.05, r"$L \sim 3$ cm", fontsize=11)
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(r"(a) 咖啡杯：湍流 Re$\sim 10^4$")

    # (b) Heller Couette: concentric cylinders + dye filament
    ax = axes[1]
    outer = Circle((0, 0), 1.0, fill=False, ec="black", lw=2)
    inner = Circle((0, 0), 0.6, fill=False, ec="black", lw=2)
    ax.add_patch(outer)
    ax.add_patch(inner)
    # Hatched inner cylinder (rotates)
    ax.add_patch(Circle((0, 0), 0.6, fill=True, fc=LGREY, alpha=0.3))
    # Dye filament initially straight, then stretched into log spiral
    th = np.linspace(0, 6 * np.pi, 300)
    r_dye = 0.6 + 0.4 * (1 - th / (6 * np.pi))
    # Log-spiral form: more wrapped near inner cylinder
    x_dye = r_dye * np.cos(th * 0.8)
    y_dye = r_dye * np.sin(th * 0.8)
    ax.plot(x_dye, y_dye, color=RED, lw=1.2, alpha=0.9, label="染料丝")
    # Rotation arrow
    arc = mpatches.FancyArrowPatch(
        (0.4, 0.45),
        (-0.3, 0.55),
        connectionstyle="arc3,rad=-0.5",
        arrowstyle="->",
        mutation_scale=15,
        color=BLUE,
        lw=1.5,
    )
    ax.add_patch(arc)
    ax.text(0.65, 0.65, r"$\omega$", color=BLUE, fontsize=14)
    ax.text(-1.1, -1.1, r"层流 Re$\ll$1, $\lambda=0$", fontsize=10)
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("(b) Heller-Couette：integrable")

    # (c) Baker's map — striation thickness halving
    ax = axes[2]
    # Stack of thinner and thinner stripes
    nlayers = [1, 2, 4, 8, 16]
    x0 = -1.0
    xspan = 0.35
    for i, n in enumerate(nlayers):
        x = x0 + i * 0.4
        stripe_h = 2.0 / n
        for j in range(n):
            color = LBLUE if j % 2 == 0 else "white"
            ax.add_patch(
                Rectangle(
                    (x, -1 + j * stripe_h),
                    xspan,
                    stripe_h,
                    fc=color,
                    ec="black",
                    lw=0.3,
                )
            )
        # Border
        ax.add_patch(Rectangle((x, -1), xspan, 2.0, fc="none", ec="black", lw=1.2))
        ax.text(x + xspan / 2, -1.2, f"N={i}\ns~L/{2**i}", ha="center", fontsize=9)
    # Arrows between
    for i in range(4):
        x_a = -1.0 + i * 0.4 + xspan + 0.02
        ax.annotate(
            "",
            xy=(x_a + 0.06, 0),
            xytext=(x_a, 0),
            arrowprops=dict(arrowstyle="->", color=RED, lw=1.5),
        )
    ax.set_xlim(-1.1, 1.0)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("(c) Baker's map：指数拉细")

    plt.tight_layout()
    out = f"{OUT}/fig1_geometry.png"
    plt.savefig(out)
    plt.close()
    print(f"saved {out}")


# ============================================================
# Figure 2: τ_mix vs Pe (log-log) with regimes
# ============================================================
def fig2_taumix_vs_Pe():
    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.xaxis.set_major_formatter(FuncFormatter(_log10_fmt))
    ax.yaxis.set_major_formatter(FuncFormatter(_log10_fmt))

    Pe = np.logspace(0, 10, 200)
    # Pure diffusion: tau_diff = Pe * (L/U), in units of L/U = 1
    tau_diff = Pe
    # Stirring (chaotic / turbulent), tau_mix ~ (1/gamma) ln(Pe)
    # Take gamma * L/U ~ Re^{1/2}; here illustrate with effective gamma = 1
    # so tau_mix ~ ln(Pe), shown for Re=1 chaotic-laminar baseline
    tau_mix_chaotic = np.log(Pe + 1)
    # Turbulent: gamma ~ Re^{1/2}, so tau_mix ~ ln(Pe)/Re^{1/2}; take Re~1e4
    Re_turb = 1e4
    tau_mix_turb = np.log(Pe * np.sqrt(Re_turb)) / np.sqrt(Re_turb)

    ax.loglog(
        Pe, tau_diff, color=GREY, lw=2, ls="--", label=r"纯扩散 $\tau_{\rm diff}=L^2/D$"
    )
    ax.loglog(
        Pe,
        tau_mix_chaotic,
        color=BLUE,
        lw=2,
        label=r"chaotic laminar $\tau_{\rm mix}\propto\ln{\rm Pe}/\lambda$",
    )
    ax.loglog(
        Pe,
        tau_mix_turb,
        color=RED,
        lw=2,
        label=r"turbulent $\tau_{\rm mix}\propto{\rm Re}^{-1/2}\ln({\rm Pe}\,{\rm Re}^{1/2})$",
    )

    # Mark coffee point
    Pe_cof = 6e6
    tau_cof = np.log(Pe_cof * np.sqrt(Re_turb)) / np.sqrt(Re_turb)
    ax.plot(Pe_cof, tau_cof, "o", color=RED, ms=10, mec="black", zorder=5)
    ax.annotate(
        "咖啡杯",
        (Pe_cof, tau_cof),
        xytext=(15, -25),
        textcoords="offset points",
        fontsize=11,
        color=RED,
        fontweight="bold",
    )
    tau_cof_diff = Pe_cof
    ax.plot(Pe_cof, tau_cof_diff, "s", color=GREY, ms=8, mec="black", zorder=5)
    ax.annotate(
        "纯扩散\n(若不搅)",
        (Pe_cof, tau_cof_diff),
        xytext=(-50, 10),
        textcoords="offset points",
        fontsize=9,
        color=GREY,
    )
    # 节省倍数
    ax.annotate(
        "",
        xy=(Pe_cof * 1.5, tau_cof_diff * 0.8),
        xytext=(Pe_cof * 1.5, tau_cof * 1.3),
        arrowprops=dict(arrowstyle="<->", color=GREEN, lw=2),
    )
    ax.text(
        Pe_cof * 2.5,
        1e3,
        r"节省" + "\n" + r"$\sim 5\times 10^3$ 倍",
        color=GREEN,
        fontsize=11,
        fontweight="bold",
    )

    # Heller demo
    Pe_hel = 1e5  # smaller Pe due to slow + lower D in glycerol
    tau_hel = np.log(Pe_hel + 1)
    ax.plot(Pe_hel, tau_hel, "^", color=BLUE, ms=10, mec="black", zorder=5)
    ax.annotate(
        "Heller 甘油\n(integrable)",
        (Pe_hel, tau_hel),
        xytext=(-90, 15),
        textcoords="offset points",
        fontsize=9,
        color=BLUE,
    )

    ax.set_xlabel(r"Péclet 数  Pe $= UL/D$")
    ax.set_ylabel(r"无量纲混合时间  $\tau / (L/U)$")
    ax.set_title("混合时间 vs Pe：log Pe 标度律")
    ax.legend(loc="upper left", frameon=True)
    ax.grid(True, which="both", ls=":", alpha=0.3)
    ax.set_xlim(1, 1e10)
    ax.set_ylim(1e-3, 1e10)

    plt.tight_layout()
    out = f"{OUT}/fig2_taumix_vs_Pe.png"
    plt.savefig(out)
    plt.close()
    print(f"saved {out}")


# ============================================================
# Figure 3: τ_mix vs τ_diff with common liquids marked
# ============================================================
def fig3_systems_comparison():
    fig, ax = plt.subplots(figsize=(8, 5.5))

    # Bar chart: time to mix 3 cm of liquid for various scenarios
    scenarios = [
        ("咖啡（搅拌）", 2, RED),
        ("咖啡（仅扩散）", 9e5, GREY),
        ("牛奶脂肪球扩散（3 cm）", 4e9, ORANGE),
        ("Heller 甘油（反演）", 60, BLUE),
        ("MEMS 微通道扩散（1 mm）", 1e3, GREEN),
        ("血浆扩散（1 mm 红细胞间）", 1e4, "#8e44ad"),
    ]
    names = [s[0] for s in scenarios]
    times = [s[1] for s in scenarios]
    colors = [s[2] for s in scenarios]
    y_pos = np.arange(len(names))

    ax.barh(y_pos, times, color=colors, alpha=0.8, edgecolor="black")
    ax.set_yticks(y_pos)
    ax.set_yticklabels(names)
    ax.set_xscale("log")
    ax.xaxis.set_major_formatter(FuncFormatter(_log10_fmt))
    ax.set_xlabel("特征时间 (秒)")
    ax.set_title("不同物理场景下的混合 / 扩散时间")
    ax.grid(True, which="both", axis="x", ls=":", alpha=0.3)
    ax.set_xlim(0.1, 1e11)

    # Reference vertical lines
    for t, lbl in [
        (60, "1 分"),
        (3600, "1 时"),
        (86400, "1 天"),
        (3.15e7, "1 年"),
        (3.15e9, "100 年"),
    ]:
        ax.axvline(t, color=LGREY, ls=":", lw=1, alpha=0.6)
        ax.text(
            t,
            len(names) - 0.3,
            lbl,
            fontsize=8,
            color=GREY,
            rotation=90,
            ha="right",
            va="top",
        )

    # Annotate the dramatic gap
    ax.annotate(
        "",
        xy=(2, 0.1),
        xytext=(9e5, 1.1),
        arrowprops=dict(arrowstyle="->", color=GREEN, lw=2, ls="--"),
    )
    ax.text(
        50,
        0.5,
        r"搅拌节省" + "\n" + r"$5\times 10^5$ 倍",
        color=GREEN,
        fontsize=10,
        fontweight="bold",
        ha="left",
    )

    plt.tight_layout()
    out = f"{OUT}/fig3_systems_comparison.png"
    plt.savefig(out)
    plt.close()
    print(f"saved {out}")


# ============================================================
# Figure 4: (Re, Sc) phase diagram — 3 regimes
# ============================================================
def fig4_regime_phase_diagram():
    fig, ax = plt.subplots(figsize=(8, 6))

    Re_min, Re_max = 1e-3, 1e7
    Sc_min, Sc_max = 1e-2, 1e5

    # Region (a): integrable laminar — Re < 1 AND no special stirring
    ax.axvspan(
        Re_min,
        1,
        alpha=0.25,
        color=BLUE,
        lw=0,
        label="(a) integrable laminar — Heller, Stokes 流",
    )
    # Region (b): chaotic laminar — Re < 100, with chaotic protocol
    ax.fill_between(
        [1, 100],
        Sc_min,
        Sc_max,
        alpha=0.25,
        color=ORANGE,
        label="(b) chaotic laminar — Aref blinking vortex",
    )
    # Region (c): turbulent — Re > 100 (or 10^3 strict)
    ax.axvspan(
        100,
        Re_max,
        alpha=0.20,
        color=RED,
        lw=0,
        label="(c) turbulent — 咖啡, stirred tank",
    )

    # Vertical dashed lines for regime boundaries
    ax.axvline(1, color=BLUE, ls="--", lw=1)
    ax.axvline(100, color=RED, ls="--", lw=1)

    # Plot real systems
    systems = [
        ("咖啡(小分子)", 6e3, 1e3, RED, "s"),
        ("咖啡(脂肪球)", 6e3, 5e6, RED, "D"),
        ("Heller 甘油", 0.1, 3e3, BLUE, "^"),
        ("空气混合(烟)", 1e4, 1.0, RED, "o"),
        ("微流控芯片", 1e-2, 1e3, BLUE, "v"),
        ("海洋温度涡", 1e6, 10, RED, "p"),
        ("Aref blinking", 10, 1e3, ORANGE, "P"),
    ]
    for name, Re_v, Sc_v, c, m in systems:
        ax.scatter(
            Re_v, Sc_v, marker=m, s=120, c=c, edgecolor="black", linewidth=1.2, zorder=5
        )
        ax.annotate(
            name,
            (Re_v, Sc_v),
            xytext=(8, 6),
            textcoords="offset points",
            fontsize=9,
            color="black",
        )

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.xaxis.set_major_formatter(FuncFormatter(_log10_fmt))
    ax.yaxis.set_major_formatter(FuncFormatter(_log10_fmt))
    ax.set_xlim(Re_min, Re_max)
    ax.set_ylim(Sc_min, Sc_max)
    ax.set_xlabel(r"Reynolds 数  Re $= UL/\nu$")
    ax.set_ylabel(r"Schmidt 数  Sc $= \nu/D$")
    ax.set_title("Stirring/Mixing 相图：Re×Sc 平面上的三个区")
    ax.grid(True, which="both", ls=":", alpha=0.3)
    ax.spines["top"].set_visible(True)
    ax.spines["right"].set_visible(True)
    ax.legend(loc="lower right", fontsize=9, framealpha=0.95)

    plt.tight_layout()
    out = f"{OUT}/fig4_regime_phase_diagram.png"
    plt.savefig(out)
    plt.close()
    print(f"saved {out}")


# ============================================================
# Figure 5: Experiment setup — Heller-style Couette
# ============================================================
def fig5_experiment_setup():
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))

    # (a) Apparatus side view
    ax = axes[0]
    # Outer cylinder
    ax.add_patch(Rectangle((-1.2, 0), 2.4, 3.0, fc="none", ec="black", lw=2))
    # Inner cylinder
    ax.add_patch(
        Rectangle((-0.8, 0.2), 1.6, 2.6, fc=LGREY, ec="black", lw=2, alpha=0.4)
    )
    # Glycerin (gap filling)
    ax.add_patch(Rectangle((-1.2, 0.2), 0.4, 2.6, fc=LBLUE, alpha=0.4))
    ax.add_patch(Rectangle((0.8, 0.2), 0.4, 2.6, fc=LBLUE, alpha=0.4))
    # Dye filament
    ax.plot([1.0, 1.0], [0.4, 2.6], color=RED, lw=2.5, label="染料丝")
    # Rotation axis arrow at top
    ax.annotate(
        "",
        xy=(0, 3.5),
        xytext=(0, 2.95),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=2),
    )
    ax.text(0.1, 3.3, r"内圆柱旋转 $\omega$", color=BLUE, fontsize=11)
    # Labels
    ax.annotate(
        "",
        xy=(-0.8, 1.5),
        xytext=(-1.2, 1.5),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.2),
    )
    ax.text(-1.0, 1.65, r"$L_{\rm gap}=1$ cm", fontsize=10, ha="center")
    ax.annotate(
        "",
        xy=(0.8, 0.1),
        xytext=(-0.8, 0.1),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.2),
    )
    ax.text(0, -0.15, r"$2 R_i = 6$ cm", fontsize=10, ha="center")
    # Outer/Inner labels
    ax.text(1.05, 2.85, "外壁", fontsize=9, color=GREY)
    ax.text(0.7, 2.85, "内壁", fontsize=9, color=GREY)
    ax.text(-1.0, 0.4, "甘油\n(η=1Pa·s)", fontsize=9, color=BLUE)
    ax.set_xlim(-2.0, 2.5)
    ax.set_ylim(-0.5, 4.0)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("(a) Heller Couette 装置（侧视）")

    # (b) Dye evolution: initial / after 4 turns / after reverse 4 turns
    ax = axes[1]
    states = ["t=0\n初始", "搅 4 圈\n(均匀色)", "再反 4 圈\n(几乎复现)"]
    for i, state in enumerate(states):
        x_c = i * 2.5
        outer = Circle((x_c, 0), 1.0, fill=False, ec="black", lw=1.5)
        inner = Circle(
            (x_c, 0), 0.6, fill=True, fc=LGREY, ec="black", lw=1.5, alpha=0.4
        )
        ax.add_patch(outer)
        ax.add_patch(inner)
        # Dye: initial straight, middle pseudo-uniform, final back-to-straight + blur
        if i == 0:
            ax.plot([x_c + 0.6, x_c + 1.0], [0, 0], color=RED, lw=2.5)
        elif i == 1:
            # Pseudo-mixed — multiple thin spiral arcs (color)
            th = np.linspace(0, 8 * np.pi, 400)
            r_d = 0.6 + 0.4 * (1 - th / (8 * np.pi))
            ax.plot(
                x_c + r_d * np.cos(th * 0.6),
                r_d * np.sin(th * 0.6),
                color=RED,
                lw=0.5,
                alpha=0.7,
            )
        else:
            # Reversed: original line + small blur
            ax.plot([x_c + 0.6, x_c + 1.0], [0, 0], color=RED, lw=2.5)
            # Blur halo
            for k in range(1, 4):
                ax.plot(
                    [x_c + 0.6, x_c + 1.0],
                    [0, 0],
                    color=RED,
                    lw=2.5 + k * 1.5,
                    alpha=0.15 / k,
                )
        ax.text(x_c, -1.4, state, ha="center", fontsize=10)
        if i < 2:
            ax.annotate(
                "",
                xy=(x_c + 1.6, 0),
                xytext=(x_c + 1.05, 0),
                arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5),
            )
    ax.text(1.25, 1.2, "正向转 4 圈", ha="center", fontsize=9, color=BLUE)
    ax.text(3.75, 1.2, "反向转 4 圈", ha="center", fontsize=9, color=BLUE)
    ax.text(
        5.5,
        -2.0,
        "残留 blur ~ √(Dt)/Δ ≈ 1-4%",
        ha="center",
        fontsize=10,
        color=RED,
        fontweight="bold",
    )
    ax.set_xlim(-1.3, 6.5)
    ax.set_ylim(-2.4, 1.6)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("(b) 染料丝演化")

    plt.tight_layout()
    out = f"{OUT}/fig5_experiment_setup.png"
    plt.savefig(out)
    plt.close()
    print(f"saved {out}")


if __name__ == "__main__":
    fig1_geometry()
    fig2_taumix_vs_Pe()
    fig3_systems_comparison()
    fig4_regime_phase_diagram()
    fig5_experiment_setup()
    print("All figures generated.")
