"""Hero figure for XHS: visualization of elastocapillary fiber clumping.
N=24 parallel fibers initially equispaced; capillary force bends outer fibers
inward forming a bundle. Each fiber follows the analytic cantilever shape
y(x) = δ_k (3x²L − x³)/(2L³) with δ_k ∝ k (Bico-Roman-Boudaoud configuration).
Pendular liquid bridges drawn at the contact points along the bundle.

Two output sizes:
  - 1:1 square (for in-article use, 10×10 inches)
  - 3:4 vertical (for XHS cover thumbnail, 8×10.67 inches)
"""

import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches
from pathlib import Path

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"

# Parameters
N = 24  # total fibers (even)
w = 0.06  # initial spacing (normalized units)
L_total = 1.0  # total fiber length
L_bend_frac = 0.55  # fraction of length that is bending region; rest is bundle
fiber_lw = 1.6

# Bundle is centered at x_bundle = 0 (the bundle axis); fibers extend from y=0 (root)
# upward to y=L_total. Roots at x = (k - (N+1)/2)*w for k=1..N.


def cantilever_profile(s, delta, L_bend):
    """Cantilever with root at s=0 (clamped), tip at s=L_bend with deflection delta.
    Analytic small-deflection solution: x_offset(s) from root,
    x = delta * (3 s^2 L - s^3) / (2 L^3) for 0 <= s <= L_bend.
    """
    s = np.asarray(s)
    return delta * (3 * s**2 * L_bend - s**3) / (2 * L_bend**3)


def make_hero(fig_size, savepath, title=None):
    fig, ax = plt.subplots(figsize=fig_size, dpi=250)
    ax.set_aspect("equal")
    ax.set_facecolor("white")

    L_bend = L_total * L_bend_frac
    L_bundle = L_total - L_bend

    fiber_color_outer = "#1f4e79"
    fiber_color_inner = "#7eb0d5"

    half = N // 2
    # roots at x = (k - half - 0.5) * w for k = 1..N (so symmetric about x=0)
    fiber_xs_root = np.array([(k - half - 0.5) * w for k in range(1, N + 1)])

    # Each fiber deflection at top: needs to reach x = 0 (or close to it, with small bundle width)
    # Outer fiber (max |x_root|) has biggest deflection.
    # bundle width small (~ N*0.5 * fiber_radius ~ small)
    fiber_radius = 0.012
    bundle_half_width = max(2 * fiber_radius, fiber_radius * np.sqrt(N))

    # Draw each fiber: bending region from y=0 (root) to y=L_bend, then bundle region y=L_bend..L_total
    s_arr = np.linspace(0, L_bend, 120)
    for i, x0 in enumerate(fiber_xs_root):
        # target x at top of bending: spread fibers across [-bundle_half_width, +bundle_half_width]
        # ordered by initial position
        # fiber i in 0..N-1; target position
        target_x = (i - (N - 1) / 2) * (2 * bundle_half_width / max(N - 1, 1)) * 0.5
        # delta from x0 to target_x
        delta = target_x - x0
        # bending segment
        x_bend = x0 + cantilever_profile(s_arr, delta, L_bend)
        y_bend = s_arr
        # bundle segment (straight)
        x_bund = np.array([target_x, target_x])
        y_bund = np.array([L_bend, L_total])

        # color by depth: outer fibers darker
        c = fiber_color_outer if abs(i - (N - 1) / 2) > N / 4 else fiber_color_inner
        lw = fiber_lw

        ax.plot(x_bend, y_bend, color=c, lw=lw, solid_capstyle="round")
        ax.plot(x_bund, y_bund, color=c, lw=lw, solid_capstyle="round")

    # Draw liquid bridges (pendular pearls) along the bundle as small ellipses
    n_pearls = 6
    pearl_ys = np.linspace(L_bend + 0.03, L_total - 0.02, n_pearls)
    for py in pearl_ys:
        pearl = mpatches.Ellipse(
            (0, py),
            2.5 * bundle_half_width,
            0.025,
            facecolor="#cfe2f3",
            edgecolor="#1f4e79",
            lw=1.0,
            alpha=0.9,
            zorder=5,
        )
        ax.add_patch(pearl)

    # Capillary "pool" at the top (slight shading suggesting wet)
    pool = mpatches.Rectangle(
        (-2 * bundle_half_width, L_total - 0.005),
        4 * bundle_half_width,
        0.012,
        facecolor="#cfe2f3",
        alpha=0.5,
        edgecolor="none",
    )
    ax.add_patch(pool)

    # Optional annotations (only on square version)
    if title is not None:
        ax.text(
            0,
            -0.08,
            title,
            ha="center",
            va="top",
            fontsize=15,
            color="#1a1a1a",
            fontweight="bold",
        )
        # caption-style sublabel
        ax.text(
            0,
            -0.13,
            r"$N=24$ 纤维  •  $L/L_{BC}\approx 4$  •  Bico–Roman–Boudaoud 几何",
            ha="center",
            va="top",
            fontsize=10,
            color="#555",
        )

    # Layout
    pad_x = N * w / 2 + 0.05
    ax.set_xlim(-pad_x, pad_x)
    ax.set_ylim(-0.2 if title else -0.05, L_total + 0.05)
    ax.axis("off")

    fig.tight_layout()
    fig.savefig(savepath, dpi=250, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved {savepath}")


OUT = Path(
    r"C:\Users\Yikuan Yan\Github\Claude-Routines\deep-articles\day-006-wet-hair\xhs\figures"
)
make_hero((10, 10), OUT / "hero_clumping_1x1.png", title="湿发的弹性毛细聚束")
make_hero((8, 10.67), OUT / "hero_clumping_3x4.png", title="湿发的弹性毛细聚束")
