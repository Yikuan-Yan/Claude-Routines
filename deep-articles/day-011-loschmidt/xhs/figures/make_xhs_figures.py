"""
XHS figures for Day 011 Loschmidt / coffee-mixing post.
Style: white background, blue-white academic palette.

Figures:
    1. hero_unmixing (1:1 and 3:4) — baker's-map lamella stretching
    2. fig_taumix_vs_Pe — log-log mixing-time scaling
    3. fig_regime_map  — Re x Sc three-regime plane
    4. fig_scale_ladder — vertical length-scale ladder (L -> eta_K -> eta_B -> molecule)

Physics numbers are pinned to derivation/article.md:
    L = 3 cm, U = 0.2 m/s, nu = 1e-6 m^2/s, D = 1e-9 m^2/s,
    Re = 6e3, Pe = 6e6, Sc = 1e3,
    eta_K = 44 um, eta_B = 1.4 um, gamma = 520 s^-1,
    tau_lamella ~ 19 ms, tau_eddy = 0.15 s, tau_diff = 1e6 s ~ 10 d.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter
from pathlib import Path

HERE = Path(__file__).parent

# -----------------------------------------------------------------------------
# Global style
# -----------------------------------------------------------------------------
plt.rcParams.update(
    {
        "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
        "axes.unicode_minus": False,
        "mathtext.fontset": "dejavusans",
        "axes.formatter.use_mathtext": True,
        "font.size": 12,
        "axes.labelsize": 13,
        "axes.titlesize": 14,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.dpi": 250,
    }
)

C_DARK = "#1f3a5f"  # deep navy (primary)
C_MED = "#4a7ab8"  # medium blue
C_LIGHT = "#a8c5e8"  # pale blue
C_PALE = "#dfeaf6"  # very pale blue (fill)
C_ACCENT = "#c0392b"  # red (highlight / critical scale)
C_GRAY = "#888888"


def _log10_fmt(x, pos):
    if x <= 0:
        return ""
    n = int(round(np.log10(x)))
    return f"$10^{{{n}}}$"


# -----------------------------------------------------------------------------
# Figure 1: HERO — baker's-map lamella stretching + scale ladder
# -----------------------------------------------------------------------------
def make_hero(fig_size, savepath, with_title=True):
    """4 stages of baker's-map stretching, plus a scale ladder on the right.

    Left panel (≈ 65% width): 4 vertically-stacked sub-axes showing the same
    square domain at successive iterations of stretch-and-fold. Initial state:
    a single thick horizontal blue stripe. After n iterations, the stripe is
    folded into 2^n thinner stripes.

    Right panel (≈ 35% width): vertical log-scale ladder L = 3 cm down to
    molecule = 0.3 nm with eta_K and eta_B marked.
    """
    fig = plt.figure(figsize=fig_size, dpi=250)
    # Two columns: left baker's map (4 rows), right scale ladder
    gs = fig.add_gridspec(
        nrows=4,
        ncols=2,
        width_ratios=[1.1, 1.0],
        height_ratios=[1, 1, 1, 1],
        hspace=0.85,
        wspace=0.50,
        left=0.05,
        right=0.94,
        top=0.90 if with_title else 0.96,
        bottom=0.05,
    )

    if with_title:
        fig.suptitle(
            "把奶拉成 1.4 μm 的薄片再让分子接管\nstretching → folding → Batchelor scale → diffusion",
            fontsize=15,
            fontweight="bold",
            y=0.97,
        )

    # ----------- LEFT: 4 stages of baker's map -----------
    n_layers_seq = [1, 4, 16, 64]
    labels = [
        r"起始：一片厚奶层  $L_0\approx$ 1 cm",
        r"搅 1 圈：折叠 4 倍  $\approx$ 2.5 mm",
        r"搅 3 圈：折叠 16 倍  $\approx$ 600 μm",
        r"搅 7 圈：折叠 64 倍  $\approx$ 150 μm",
    ]
    for row, (n_layers, label) in enumerate(zip(n_layers_seq, labels)):
        ax = fig.add_subplot(gs[row, 0])
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_color("#999")
            spine.set_linewidth(0.8)

        # Draw n_layers horizontal blue stripes equally distributed
        stripe_h = 1.0 / (2 * n_layers)  # half of the period is blue
        for k in range(n_layers):
            y0 = (k + 0.25) / n_layers
            rect = Rectangle(
                (0, y0), 1, stripe_h, facecolor=C_MED, edgecolor="none", alpha=0.9
            )
            ax.add_patch(rect)
        ax.text(
            0.5,
            -0.18,
            label,
            transform=ax.transAxes,
            fontsize=10,
            ha="center",
            va="top",
            color="#222",
        )

    # ----------- RIGHT: scale ladder -----------
    ax_lad = fig.add_subplot(gs[:, 1])
    ax_lad.set_xlim(0, 1)
    # y in log10(meters) units: L = 0.03 m -> log10 = -1.52; molecule 3e-10 -> -9.52
    y_min, y_max = -9.7, -1.3
    ax_lad.set_ylim(y_min, y_max)
    ax_lad.set_xticks([])
    for spine in ["top", "right", "bottom"]:
        ax_lad.spines[spine].set_visible(False)
    ax_lad.spines["left"].set_color("#666")

    # Draw the vertical bar (gradient via many thin rectangles)
    n_bar = 200
    xs_bar = 0.18
    bar_w = 0.18
    ys = np.linspace(y_min, y_max, n_bar)
    cmap_bar = plt.cm.Blues
    for i in range(n_bar - 1):
        # darker at top (large L), lighter at bottom (molecule)
        frac = i / n_bar
        ax_lad.add_patch(
            Rectangle(
                (xs_bar, ys[i]),
                bar_w,
                ys[i + 1] - ys[i],
                facecolor=cmap_bar(0.85 - 0.65 * frac),
                edgecolor="none",
            )
        )

    # Tick the bar with named scales
    scales = [
        (np.log10(0.03), "L = 3 cm", "杯子", C_DARK, True),
        (np.log10(4.4e-5), "η_K = 44 μm", "Kolmogorov 微尺度", "#444", False),
        (np.log10(1.4e-6), "η_B = 1.4 μm", "Batchelor 微尺度", C_ACCENT, True),
        (np.log10(3e-10), "d ≈ 0.3 nm", "水分子直径", "#444", False),
    ]
    for y, name, note, color, hi in scales:
        # marker line
        ax_lad.plot(
            [xs_bar - 0.02, xs_bar + bar_w + 0.02],
            [y, y],
            color=color,
            lw=2.0 if hi else 1.0,
        )
        # label
        ax_lad.text(
            xs_bar + bar_w + 0.05,
            y + 0.05,
            name,
            fontsize=11,
            color=color,
            fontweight="bold" if hi else "normal",
            va="bottom",
            ha="left",
        )
        ax_lad.text(
            xs_bar + bar_w + 0.05,
            y - 0.05,
            note,
            fontsize=9,
            color=color,
            va="top",
            ha="left",
            style="italic",
        )

    # Y-axis label
    ax_lad.text(
        -0.05,
        0.5,
        "尺度 (log scale)",
        transform=ax_lad.transAxes,
        rotation=90,
        fontsize=11,
        va="center",
        ha="center",
        color="#444",
    )

    # Annotation: arrow pointing to eta_B with "扩散接管" caption
    ax_lad.annotate(
        "拉到这里\n分子扩散接管\n（2 ms 填平）",
        xy=(xs_bar, np.log10(1.4e-6)),
        xycoords="data",
        xytext=(xs_bar - 0.05, np.log10(1.4e-6) - 1.5),
        textcoords="data",
        fontsize=9,
        color=C_ACCENT,
        ha="right",
        va="top",
        arrowprops=dict(arrowstyle="->", color=C_ACCENT, lw=1.2),
    )

    plt.savefig(savepath, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    print(f"saved {savepath}")


# -----------------------------------------------------------------------------
# Figure 2: tau_mix vs Pe (log-log) with coffee point
# -----------------------------------------------------------------------------
def make_taumix_vs_pe(savepath):
    fig, ax = plt.subplots(figsize=(8, 6), dpi=250)
    Pe = np.logspace(0, 9, 400)

    # Use universal time L/U set to 1 second. Then tau_diff = Pe (in units of L/U).
    # tau_stir = (Re^{-1/2}) * (1/2) ln(Pe * Re^{1/2}); for Re ~ 6000,
    # Re^{1/2} = 77.5, so tau_stir ~ (1/77.5) * 0.5 * ln(77.5 Pe). But this is
    # turbulent only; for chaotic-laminar we use tau_stir = (1/gamma) ln(Pe) with
    # gamma * (L/U) ~ 1. To keep the plot conceptual, we plot:
    #   tau_diff_curve = Pe          (pure diffusion, no stirring)
    #   tau_stir_curve = ln(Pe)      (stirring + Batchelor scaling)
    # both in units of L/U seconds.

    tau_diff = Pe  # ~ Pe
    tau_stir = np.log(Pe)  # ~ ln Pe
    tau_stir[tau_stir < 1] = 1  # floor

    ax.loglog(
        Pe, tau_diff, color=C_GRAY, lw=2.2, ls="--", label="纯分子扩散  τ ~ Pe·(L/U)"
    )
    ax.loglog(
        Pe, tau_stir, color=C_DARK, lw=2.6, label="湍流搅拌  τ ~ ln(Pe)·(L/U)/√Re"
    )

    # Coffee point
    Pe_coffee = 6e6
    tau_diff_coffee = Pe_coffee  # in units of L/U=0.15 s -> 0.9e6 s ~ 10 days
    tau_stir_coffee = np.log(
        Pe_coffee
    )  # ~16, * (L/U)/sqrt(Re) ~ 16*0.15/77 = 0.03 s? actually use real numbers
    # Real coffee numbers: tau_diff = 1e6 s, tau_mix = 2 s -> ratio 5e5
    # We'll overlay both points with the real units annotations
    ax.scatter(
        [Pe_coffee],
        [tau_diff_coffee],
        s=130,
        marker="o",
        color=C_GRAY,
        edgecolor="black",
        zorder=5,
    )
    ax.scatter(
        [Pe_coffee],
        [tau_stir_coffee],
        s=160,
        marker="*",
        color=C_ACCENT,
        edgecolor="black",
        zorder=5,
    )

    ax.annotate(
        "不搅 →\n约 10 天",
        xy=(Pe_coffee, tau_diff_coffee),
        xytext=(Pe_coffee * 1.6, tau_diff_coffee * 0.18),
        fontsize=11,
        color="#222",
        ha="left",
        va="top",
        arrowprops=dict(arrowstyle="->", color="#444", lw=1),
    )
    ax.annotate(
        "搅 4 圈 → 约 2 秒",
        xy=(Pe_coffee, tau_stir_coffee),
        xytext=(Pe_coffee * 0.04, tau_stir_coffee * 0.18),
        fontsize=12,
        color=C_ACCENT,
        fontweight="bold",
        ha="left",
        va="top",
        arrowprops=dict(arrowstyle="->", color=C_ACCENT, lw=1.2),
    )

    # Annotation: savings factor at coffee Pe — placed in lower-right empty area
    ax.text(
        4e1,
        3e3,
        r"咖啡杯  Pe $= 6 \times 10^{6}$"
        + "\n"
        + r"节省 $\sim$ Pe / ln(Pe)"
        + "\n"
        + r"$\approx 4 \times 10^{5}$ 倍",
        fontsize=12,
        color=C_DARK,
        bbox=dict(boxstyle="round,pad=0.4", fc=C_PALE, ec=C_MED, lw=1.0),
    )

    # Shade the "stirring wins" region
    ax.fill_between(
        Pe,
        tau_stir,
        tau_diff,
        where=(tau_diff > tau_stir),
        color=C_PALE,
        alpha=0.5,
        label="搅拌节省",
    )

    ax.set_xlabel("Péclet 数  Pe = U L / D", fontsize=13)
    ax.set_ylabel("混合时间 / (L/U)  （无量纲）", fontsize=13)
    ax.set_title("搅拌把混合时间从 ∝Pe 压到 ∝ln(Pe)", fontsize=14, fontweight="bold")
    ax.xaxis.set_major_formatter(FuncFormatter(_log10_fmt))
    ax.yaxis.set_major_formatter(FuncFormatter(_log10_fmt))
    ax.grid(True, which="both", color="#eee", lw=0.5)
    ax.legend(loc="upper left", framealpha=0.92)
    ax.set_xlim(1, 1e9)
    ax.set_ylim(1, 1e9)
    for spine in ax.spines.values():
        spine.set_color("#666")

    plt.tight_layout()
    plt.savefig(savepath, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    print(f"saved {savepath}")


# -----------------------------------------------------------------------------
# Figure 3: regime map on (Re, Sc) plane
# -----------------------------------------------------------------------------
def make_regime_map(savepath):
    fig, ax = plt.subplots(figsize=(8.5, 6.5), dpi=250)

    # Axes: log Re vs log Sc
    Re = np.logspace(-2, 6, 400)
    Sc = np.logspace(-2, 5, 400)
    ReG, ScG = np.meshgrid(Re, Sc)

    # Region (a) integrable: Re < 1 AND Sc > 10 (low Re, high Sc — Heller Couette)
    # Region (b) chaotic laminar: 1 <= Re < 1e3 (regardless of Sc, but typically Sc > 1)
    # Region (c) turbulent: Re >= 1e3
    region = np.zeros_like(ReG)
    region[(ReG >= 1) & (ReG < 1e3)] = 1
    region[ReG >= 1e3] = 2

    # Plot shaded regions using contourf
    from matplotlib.colors import ListedColormap

    cmap_r = ListedColormap([C_LIGHT, "#f5d4a0", "#e8a99f"])  # blue, orange, red
    ax.contourf(ReG, ScG, region, levels=[-0.5, 0.5, 1.5, 2.5], cmap=cmap_r, alpha=0.7)

    # Boundary lines
    ax.axvline(1, color="#444", lw=1.2, ls="--")
    ax.axvline(1e3, color="#444", lw=1.2, ls="--")

    # Real systems markers: (Re, Sc, label, color, label_dx_log, label_dy_log)
    points = [
        (0.08, 1e4, "Heller 甘油 Couette", C_DARK, 0.18, 0.18),
        (3.0, 30, "Aref blinking\nvortex", C_DARK, 0.18, 0.18),
        (6e3, 1e3, "★ 你的咖啡杯", C_ACCENT, 0.15, 0.20),
        (1e5, 1e3, "厨房搅拌机", C_DARK, 0.15, 0.18),
        (1e2, 1.0, r"气体里搅拌 (Sc$\approx$1)", C_DARK, 0.15, -0.45),
        (1e3, 3e4, "黏液 / 高分子溶液", C_DARK, -0.05, 0.18),
        (30, 1.5e4, "微流控芯片\n(Pe 高 Re 低)", C_DARK, 0.18, 0.18),
    ]
    for re, sc, label, color, dx, dy in points:
        is_coffee = label.startswith("★")
        ax.scatter(
            [re],
            [sc],
            s=260 if is_coffee else 110,
            color=C_ACCENT if is_coffee else "white",
            edgecolor=color,
            lw=1.6,
            marker="o",
            zorder=4,
        )
        ax.annotate(
            label,
            xy=(re, sc),
            xytext=(re * 10**dx, sc * 10**dy),
            fontsize=10 if not is_coffee else 11,
            fontweight="bold" if is_coffee else "normal",
            color=color,
            ha="left",
            va="bottom",
        )

    # Region labels
    ax.text(
        0.04,
        5e-2,
        "(a) integrable 层流\nλ=0  →  可反搅",
        fontsize=11,
        color=C_DARK,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C_DARK, alpha=0.9),
    )
    ax.text(
        10,
        5e-2,
        "(b) chaotic 层流\nλ>0  Aref",
        fontsize=11,
        color="#8b6914",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#8b6914", alpha=0.9),
    )
    ax.text(
        1e4,
        5e-2,
        "(c) turbulent\nλ >> 0  →  不可反搅",
        fontsize=11,
        color=C_ACCENT,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C_ACCENT, alpha=0.9),
    )

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1e-2, 1e6)
    ax.set_ylim(1e-2, 1e5)
    ax.set_xlabel("Reynolds 数  Re = U L / ν", fontsize=13)
    ax.set_ylabel("Schmidt 数  Sc = ν / D", fontsize=13)
    ax.set_title("搅拌相图：哪些系统能反搅？", fontsize=14, fontweight="bold")
    ax.xaxis.set_major_formatter(FuncFormatter(_log10_fmt))
    ax.yaxis.set_major_formatter(FuncFormatter(_log10_fmt))
    ax.grid(True, which="both", color="#ddd", lw=0.5)

    for spine in ax.spines.values():
        spine.set_color("#666")
    plt.tight_layout()
    plt.savefig(savepath, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    print(f"saved {savepath}")


# -----------------------------------------------------------------------------
# Figure 4: vertical scale ladder with diffusion times
# -----------------------------------------------------------------------------
def make_scale_ladder(savepath):
    fig, ax = plt.subplots(figsize=(7, 8.5), dpi=250)
    y_min, y_max = -9.7, -1.3
    ax.set_xlim(0, 1)
    ax.set_ylim(y_min, y_max)
    ax.set_xticks([])
    for spine in ["top", "right", "bottom"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#666")

    # gradient bar
    n_bar = 300
    xs_bar = 0.30
    bar_w = 0.16
    ys = np.linspace(y_min, y_max, n_bar)
    cmap_bar = plt.cm.Blues
    for i in range(n_bar - 1):
        frac = i / n_bar
        ax.add_patch(
            Rectangle(
                (xs_bar, ys[i]),
                bar_w,
                ys[i + 1] - ys[i],
                facecolor=cmap_bar(0.88 - 0.7 * frac),
                edgecolor="none",
            )
        )

    scales = [
        (
            np.log10(0.03),
            "L  ≈ 3 cm",
            "杯子 / 大涡尺度",
            "扩散填平要 10 天",
            C_DARK,
            True,
        ),
        (
            np.log10(4.4e-5),
            "η_K ≈ 44 μm",
            "Kolmogorov 微尺度",
            "动量耗散，黏性接管",
            "#444",
            False,
        ),
        (
            np.log10(1.4e-6),
            "η_B ≈ 1.4 μm",
            "Batchelor 微尺度",
            "★ 浓度耗散尺度\n  分子扩散 2 ms 填平",
            C_ACCENT,
            True,
        ),
        (
            np.log10(1e-7),
            "≈ 100 nm",
            "可见光波长上限",
            "光学不可分辨之下",
            C_GRAY,
            False,
        ),
        (np.log10(3e-10), "d ≈ 0.3 nm", "水分子直径", "分子热运动尺度", "#444", False),
    ]
    for y, name, sub, note, color, hi in scales:
        ax.plot(
            [xs_bar - 0.02, xs_bar + bar_w + 0.02],
            [y, y],
            color=color,
            lw=2.2 if hi else 1.2,
        )
        # name (right side)
        ax.text(
            xs_bar + bar_w + 0.04,
            y + 0.06,
            name,
            fontsize=12,
            color=color,
            fontweight="bold" if hi else "normal",
            va="bottom",
            ha="left",
        )
        ax.text(
            xs_bar + bar_w + 0.04,
            y - 0.05,
            sub,
            fontsize=9.5,
            color=color,
            va="top",
            ha="left",
            style="italic",
        )
        # left side: physics meaning
        ax.text(
            xs_bar - 0.04, y, note, fontsize=10, color=color, va="center", ha="right"
        )

    # Span bracket: "搅拌负责" L -> eta_B
    bracket_x = xs_bar + bar_w + 0.42
    ax.plot(
        [bracket_x, bracket_x + 0.04, bracket_x + 0.04, bracket_x],
        [np.log10(0.03), np.log10(0.03), np.log10(1.4e-6), np.log10(1.4e-6)],
        color=C_DARK,
        lw=1.6,
    )
    ax.text(
        bracket_x + 0.05,
        (np.log10(0.03) + np.log10(1.4e-6)) / 2,
        "advection\n(搅拌)\n负责 4 个量级",
        fontsize=10.5,
        color=C_DARK,
        va="center",
        ha="left",
        fontweight="bold",
    )

    ax.plot(
        [bracket_x, bracket_x + 0.04, bracket_x + 0.04, bracket_x],
        [np.log10(1.4e-6), np.log10(1.4e-6), np.log10(3e-10), np.log10(3e-10)],
        color=C_ACCENT,
        lw=1.6,
    )
    ax.text(
        bracket_x + 0.05,
        (np.log10(1.4e-6) + np.log10(3e-10)) / 2,
        "diffusion\n(扩散)\n负责剩下 3.7 量级",
        fontsize=10.5,
        color=C_ACCENT,
        va="center",
        ha="left",
        fontweight="bold",
    )

    ax.set_title(
        "咖啡里「奶 → 咖啡」要跨越的尺度阶梯\n搅拌只能把奶拉到 Batchelor scale，剩下交给分子",
        fontsize=13,
        fontweight="bold",
        pad=15,
    )
    ax.text(
        -0.03,
        0.5,
        "长度 (log scale)",
        transform=ax.transAxes,
        rotation=90,
        fontsize=11,
        va="center",
        ha="center",
        color="#444",
    )

    plt.tight_layout()
    plt.savefig(savepath, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)
    print(f"saved {savepath}")


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    make_hero((10, 10), HERE / "hero_unmixing_1x1.png", with_title=True)
    make_hero((8, 10.67), HERE / "hero_unmixing_3x4.png", with_title=True)
    make_taumix_vs_pe(HERE / "fig_taumix_vs_Pe.png")
    make_regime_map(HERE / "fig_regime_map.png")
    make_scale_ladder(HERE / "fig_scale_ladder.png")
    print("\nall figures done.")
