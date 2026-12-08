"""Fig 3: Elastocapillary phase diagram for wet-fiber clumping.
(a) Cluster size N* vs L/L_BC for several inter-fiber spacings.
(b) L_BC for various materials/water, marking the hair regime.

Scaling: L_BC = sqrt(E r^3 / gamma)
Bico-Roman-Boudaoud 2004 scaling for N plates clumping:
   L_d^4 = (9/16) N^3 w^2 L_EC^2  =>  N* ~ (L^2 / (w L_BC))^(2/3)
"""

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"
plt.rcParams.update(
    {
        "font.size": 12,
        "axes.titlesize": 14,
        "axes.labelsize": 13,
        "legend.fontsize": 11,
        "xtick.labelsize": 11,
        "ytick.labelsize": 11,
    }
)

gamma = 72e-3  # N/m

# ============ Panel (a): N* vs L/L_BC ============
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# x-axis: L/L_BC, from 0.3 to 100
LL = np.geomspace(0.3, 100, 400)

# Use the Bico scaling: L_d^4 = (9/16) N^3 w^2 L_BC^2
# with L_d = L (fully clumped along fiber length)
# => N = ((16/9) * L^4 / (w^2 L_BC^2))^(1/3) = (16/9)^(1/3) * (L/L_BC)^(4/3) * (L_BC/w)^(2/3)
# Let u = L/L_BC, v = w/L_BC. Then N = (16/9)^(1/3) * u^(4/3) / v^(2/3)

prefactor = (16.0 / 9.0) ** (1.0 / 3.0)

# different w/L_BC values, corresponding roughly to dense / medium / sparse hair
v_values = [1e-3, 1e-2, 1e-1]  # w/L_BC
labels_v = [
    r"$w/L_{BC}=10^{-3}$ (密集)",
    r"$w/L_{BC}=10^{-2}$ (典型头发)",
    r"$w/L_{BC}=10^{-1}$ (稀疏)",
]
colors = ["#1f77b4", "#d62728", "#2ca02c"]

for v, lab, col in zip(v_values, labels_v, colors):
    N = prefactor * LL ** (4.0 / 3.0) / v ** (2.0 / 3.0)
    N = np.clip(N, 1.0, None)
    ax1.loglog(LL, N, lw=2.2, color=col, label=lab)

# threshold line N=1
ax1.axhline(1.0, color="gray", linestyle=":", lw=1.0)
ax1.text(0.35, 1.2, "无簇 (N=1)", color="gray", fontsize=10)

# Mark human hair point: L=20 cm, w=0.5 mm, L_BC=4.82 cm
LBC_hair = np.sqrt(3.9e9 * (3.5e-5) ** 3 / gamma)  # m
L_hair = 0.20  # m
w_hair = 5e-4  # m
u_hair = L_hair / LBC_hair
v_hair = w_hair / LBC_hair
N_hair = prefactor * u_hair ** (4.0 / 3.0) / v_hair ** (2.0 / 3.0)
ax1.plot(u_hair, N_hair, "o", color="black", ms=10, zorder=5)
ax1.annotate(
    f"  人发\n  $L/L_{{BC}}={u_hair:.1f}$\n  $N^*\\approx{N_hair:.0f}$",
    xy=(u_hair, N_hair),
    xytext=(u_hair * 1.3, N_hair * 0.25),
    fontsize=11,
    arrowprops=dict(arrowstyle="->", color="black", lw=1),
)

# Wet portion only (L_wet = 5 cm)
L_wet = 0.05
u_wet = L_wet / LBC_hair
N_wet = prefactor * u_wet ** (4.0 / 3.0) / v_hair ** (2.0 / 3.0)
ax1.plot(u_wet, N_wet, "s", color="darkorange", ms=10, zorder=5)
ax1.annotate(
    f"  局部湿\n  $L_{{wet}}=5$ cm\n  $N^*\\approx{N_wet:.0f}$",
    xy=(u_wet, N_wet),
    xytext=(u_wet * 1.2, N_wet * 3),
    fontsize=11,
    color="darkorange",
    arrowprops=dict(arrowstyle="->", color="darkorange", lw=1),
)

ax1.set_xlabel(r"无量纲长度 $L/L_{BC}$")
ax1.set_ylabel(r"最大簇尺寸 $N^*$")
ax1.set_title(r"(a) 簇尺寸标度 $N^*\sim (L/L_{BC})^{4/3}(L_{BC}/w)^{2/3}$")
ax1.grid(True, which="both", alpha=0.3)
ax1.legend(loc="upper left", framealpha=0.95)
ax1.set_xlim(0.3, 100)
ax1.set_ylim(0.5, 1e4)

# ============ Panel (b): L_BC for several materials ============
materials = [
    ("人发\n(E=3.9 GPa)", 3.9e9, 3.5e-5, "#d62728"),
    ("狗毛\n(E=2 GPa)", 2.0e9, 2.0e-5, "#8c564b"),
    ("玻璃纤维\n(E=70 GPa)", 7.0e10, 5.0e-6, "#1f77b4"),
    ("PDMS lamella\n(E~1 MPa,\nh=0.1 mm)", 1.0e6, 5.0e-5, "#2ca02c"),
    ("钢纤维\n(E=200 GPa)", 2.0e11, 1.0e-5, "#9467bd"),
]

names = [m[0] for m in materials]
LBCs = [np.sqrt(m[1] * m[2] ** 3 / gamma) * 1e3 for m in materials]  # mm
cols = [m[3] for m in materials]

bars = ax2.barh(range(len(materials)), LBCs, color=cols, alpha=0.8, edgecolor="black")
for i, (n, lbc) in enumerate(zip(names, LBCs)):
    ax2.text(lbc * 1.1, i, f"{lbc:.2f} mm", va="center", fontsize=10)

ax2.set_yticks(range(len(materials)))
ax2.set_yticklabels(names, fontsize=10)
ax2.set_xscale("log")
ax2.set_xlabel(r"弹性毛细长度 $L_{BC}=\sqrt{Er^3/\gamma}$ (mm)")
ax2.set_title("(b) 不同纤维材料的 $L_{BC}$ (水, $\\gamma=72$ mN/m)")
ax2.set_xlim(1e-2, 1e4)
ax2.grid(True, which="major", axis="x", alpha=0.3)

# annotation: typical hair length L=20 cm marker
ax2.axvline(200, color="red", linestyle="--", lw=1.5)
ax2.text(220, 0.5, r"典型发长" + "\n$L=20$ cm", color="red", fontsize=10)

plt.tight_layout()
plt.savefig(
    r"C:\Users\Yikuan Yan\Github\Claude-Routines\deep-articles\day-006-wet-hair\derivation\figures\fig3_phase_diagram.png",
    dpi=250,
    bbox_inches="tight",
)
plt.close()
print(f"L_BC for hair: {LBC_hair * 1e3:.2f} mm = {LBC_hair * 100:.2f} cm")
print(f"N* (full hair L=20cm, w=0.5mm): {N_hair:.1f}")
print(f"N* (wet portion L=5cm, w=0.5mm): {N_wet:.1f}")
print("Fig 3 saved.")
