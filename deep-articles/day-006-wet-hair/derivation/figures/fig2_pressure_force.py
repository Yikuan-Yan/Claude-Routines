"""Fig 2: Laplace pressure and capillary bridge force vs dimensionless gap d/R,
for three contact angles. Mark typical hair operating point.
Also: regime boundary where bridge becomes Plateau-Rayleigh unstable.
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

# Parameters (SI)
gamma = 72e-3  # N/m, water at 20 C
R_hair = 35e-6  # m, hair radius
L_b = 1e-3  # m, bridge axial length (representative)

# Dimensionless gap
xi = np.geomspace(1e-3, 2.0, 400)  # d / R
d = xi * R_hair

thetas = [0.0, np.deg2rad(30), np.deg2rad(60), np.deg2rad(85)]
labels = [
    r"$\theta=0^\circ$ (perfect wetting)",
    r"$\theta=30^\circ$",
    r"$\theta=60^\circ$",
    r"$\theta=85^\circ$",
]
colors = ["#1f77b4", "#2ca02c", "#ff7f0e", "#d62728"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

# ============ Laplace pressure ============
for th, lab, col in zip(thetas, labels, colors):
    dP = 2 * gamma * np.cos(th) / d  # Pa
    # mask theta=85 which gives small cos
    ax1.loglog(xi, dP / 1e3, lw=2, color=col, label=lab)

ax1.axvline(0.3, color="gray", linestyle=":", lw=1)
ax1.text(
    0.32,
    1.5,
    r"典型湿发: $d/R \sim 0.3$",
    color="gray",
    fontsize=10,
    rotation=90,
    va="bottom",
)
ax1.set_xlabel(r"无量纲间隙 $d/R$")
ax1.set_ylabel(r"Laplace 压差 $|\Delta P|$ (kPa)")
ax1.set_title("(a) 液桥内压差")
ax1.grid(True, which="both", alpha=0.3)
ax1.legend(loc="upper right", framealpha=0.95)
ax1.set_xlim(1e-3, 2)
ax1.set_ylim(1e-1, 1e4)

# ============ Capillary bridge force per unit length ============
# F / L_b ~ 2 R Delta P + 2 gamma sin(theta)  (per unit axial length)
# In the d << R limit, simplified to: F/L ~ gamma * sqrt(R/d) * cos(theta) (factor of order 1)
# Use the full geometric formula: pressure acts over projected width 2 R sin(phi)
# where sin(phi) ≈ sqrt(d/R) for small gap.

for th, lab, col in zip(thetas, labels, colors):
    # projected width approximation 2 R sin(phi); for narrow gap sin(phi) ~ sqrt(d/R)
    sin_phi = np.minimum(np.sqrt(d / R_hair), 1.0)
    width = 2 * R_hair * sin_phi
    F_press = (2 * gamma * np.cos(th) / d) * width  # per unit L_b
    F_tens = 2 * gamma * np.sin(th)  # tension pulling along contact line
    F_total = F_press + F_tens  # per unit axial length, N/m
    # multiply by L_b to get force per bridge
    F = F_total * L_b * 1e6  # in μN
    ax2.loglog(xi, F, lw=2, color=col, label=lab)

ax2.axvline(0.3, color="gray", linestyle=":", lw=1)
ax2.text(0.32, 0.3, r"典型湿发", color="gray", fontsize=10, rotation=90, va="bottom")
ax2.axhline(1.0, color="#999", linestyle="--", lw=1)
ax2.text(1.5e-3, 1.2, r"$1\;\mu$N", color="#666", fontsize=9)

ax2.set_xlabel(r"无量纲间隙 $d/R$")
ax2.set_ylabel(r"单个液桥力 $F$ ($\mu$N) — for $L_b=1$ mm")
ax2.set_title("(b) 单液桥粘合力")
ax2.grid(True, which="both", alpha=0.3)
ax2.legend(loc="upper right", framealpha=0.95)
ax2.set_xlim(1e-3, 2)
ax2.set_ylim(1e-1, 1e4)

plt.tight_layout()
plt.savefig(
    r"C:\Users\Yikuan Yan\Github\Claude-Routines\deep-articles\day-006-wet-hair\derivation\figures\fig2_pressure_force.png",
    dpi=250,
    bbox_inches="tight",
)
plt.close()
print("Fig 2 saved.")
