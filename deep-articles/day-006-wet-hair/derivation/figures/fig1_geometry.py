"""Fig 1: Geometry of liquid bridge between two parallel cylindrical fibers.
Left panel: end-on cross-section showing meniscus, contact angle, gap d.
Right panel: side view (pendular ring of axial extent L_b) and force schematic.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"
plt.rcParams.update({"font.size": 12, "axes.titlesize": 14, "axes.labelsize": 13})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5))

# ============== Panel A: end-on cross-section ==============
R = 1.0
d = 0.9
theta = np.deg2rad(30.0)  # contact angle (damaged hair)

# centers of two cylinders
x1, y1 = 0.0, -(R + d / 2)
x2, y2 = 0.0, +(R + d / 2)

# Draw fibers
for xc, yc in [(x1, y1), (x2, y2)]:
    c = plt.Circle((xc, yc), R, facecolor="#cccccc", edgecolor="black", lw=1.5)
    ax1.add_patch(c)

# Meniscus: arc on each side, radius r_m = d/(2 cos theta)
r_m = d / (2.0 * np.cos(theta))
# meniscus center sits at lateral offset x_m from axis
# Contact point on top fiber: angle phi from vertical such that the tangent line
# makes angle theta with the surface.
# For our purposes, draw a stylized concave arc on right side spanning between
# the two contact points.
phi_contact = np.arcsin(r_m * np.cos(theta) / R)
# contact points
P1 = (R * np.sin(phi_contact), y1 + R * np.cos(phi_contact))
P2 = (R * np.sin(phi_contact), y2 - R * np.cos(phi_contact))

# center of meniscus arc lies further to right
# by geometry, meniscus arc passes through P1, P2 with curvature center on right
mid = ((P1[0] + P2[0]) / 2.0, (P1[1] + P2[1]) / 2.0)
chord = np.hypot(P1[0] - P2[0], P1[1] - P2[1])
# arc bulges inward (concave from liquid side) → curvature center on RIGHT (outside liquid)
h_arc = np.sqrt(max(r_m**2 - (chord / 2) ** 2, 0))
arc_cx = mid[0] + h_arc
arc_cy = mid[1]
theta1_arc = np.degrees(np.arctan2(P2[1] - arc_cy, P2[0] - arc_cx))
theta2_arc = np.degrees(np.arctan2(P1[1] - arc_cy, P1[0] - arc_cx))
# draw arc on right side
arc_right = mpatches.Arc(
    (arc_cx, arc_cy),
    2 * r_m,
    2 * r_m,
    theta1=theta1_arc,
    theta2=theta2_arc,
    color="#1f77b4",
    lw=2.0,
)
ax1.add_patch(arc_right)
# mirror arc on left side
arc_left = mpatches.Arc(
    (-arc_cx, arc_cy),
    2 * r_m,
    2 * r_m,
    theta1=180.0 - theta2_arc,
    theta2=180.0 - theta1_arc,
    color="#1f77b4",
    lw=2.0,
)
ax1.add_patch(arc_left)

# Fill liquid (rough polygon)
n_pts = 40
ang = np.linspace(np.radians(theta1_arc), np.radians(theta2_arc), n_pts)
right_x = arc_cx + r_m * np.cos(ang)
right_y = arc_cy + r_m * np.sin(ang)
ang2 = np.linspace(np.radians(180 - theta1_arc), np.radians(180 - theta2_arc), n_pts)
left_x = -arc_cx + r_m * np.cos(ang2)
left_y = arc_cy + r_m * np.sin(ang2)
poly_x = np.concatenate([right_x, left_x[::-1]])
poly_y = np.concatenate([right_y, left_y[::-1]])
ax1.fill(poly_x, poly_y, color="#cfe2f3", alpha=0.85)

# labels
ax1.annotate(
    "",
    xy=(0, y2 - R),
    xytext=(0, y1 + R),
    arrowprops=dict(arrowstyle="<->", color="red", lw=1.5),
)
ax1.text(0.05, 0, r"$d$", color="red", fontsize=14, va="center")

ax1.annotate(
    "",
    xy=(-R * 0.7, y1 - R * 0.7 / np.sqrt(2) + 0.1),
    xytext=(0, y1),
    arrowprops=dict(arrowstyle="->", color="black", lw=1.0),
)
ax1.text(-R * 0.4, y1 - 0.3, r"$R$", fontsize=13)

ax1.text(1.7, y1, "纤维 A", fontsize=11, va="center")
ax1.text(1.7, y2, "纤维 B", fontsize=11, va="center")
ax1.text(
    0.0,
    2.4,
    r"弯月面 $r_m \approx d/(2\cos\theta)$",
    color="#1f77b4",
    fontsize=11,
    ha="center",
)
ax1.text(
    -2.6, 0, "液桥内\n" + r"$\Delta P<0$", fontsize=11, color="#1f4e79", ha="center"
)

# contact angle arc at P2 (top fiber)
angle_arc = mpatches.Arc(
    P2,
    0.35,
    0.35,
    theta1=180 + np.degrees(phi_contact) - np.degrees(theta),
    theta2=180 + np.degrees(phi_contact),
    color="darkgreen",
    lw=1.5,
)
ax1.add_patch(angle_arc)
ax1.text(P2[0] - 0.25, P2[1] - 0.18, r"$\theta$", color="darkgreen", fontsize=12)

ax1.set_xlim(-3.2, 3.2)
ax1.set_ylim(-3.2, 3.2)
ax1.set_aspect("equal")
ax1.axis("off")
ax1.set_title("(a) 端面剖面：弯月面与接触角", fontsize=12)

# ============== Panel B: side view (axial) ==============
# two long fibers, axial direction = x; gap exaggerated
L_total = 6.0
gap = 0.35
R2 = 0.45
ax2.add_patch(
    mpatches.Rectangle(
        (0, -R2 - gap / 2 - R2),
        L_total,
        2 * R2,
        facecolor="#cccccc",
        edgecolor="black",
        lw=1.2,
    )
)
ax2.add_patch(
    mpatches.Rectangle(
        (0, +gap / 2), L_total, 2 * R2, facecolor="#cccccc", edgecolor="black", lw=1.2
    )
)

# pendular bridges (drops) along the axis
bridge_xs = [1.2, 2.8, 4.4]
L_b = 0.7
for x0 in bridge_xs:
    bridge = mpatches.FancyBboxPatch(
        (x0 - L_b / 2, -gap / 2 - 0.05),
        L_b,
        gap + 0.1,
        boxstyle="round,pad=0.02,rounding_size=0.18",
        facecolor="#cfe2f3",
        edgecolor="#1f77b4",
        lw=1.5,
    )
    ax2.add_patch(bridge)

# arrows: capillary attraction
for x0 in bridge_xs:
    ax2.annotate(
        "",
        xy=(x0, gap / 2),
        xytext=(x0, gap / 2 + 0.55),
        arrowprops=dict(arrowstyle="->", color="red", lw=1.5),
    )
    ax2.annotate(
        "",
        xy=(x0, -gap / 2),
        xytext=(x0, -gap / 2 - 0.55),
        arrowprops=dict(arrowstyle="->", color="red", lw=1.5),
    )

# labels
ax2.annotate(
    "",
    xy=(bridge_xs[0] - L_b / 2, 1.55),
    xytext=(bridge_xs[0] + L_b / 2, 1.55),
    arrowprops=dict(arrowstyle="<->", color="black", lw=1.2),
)
ax2.text(bridge_xs[0], 1.7, r"$L_b$", ha="center", fontsize=12)

ax2.annotate(
    "",
    xy=(bridge_xs[0] + L_b / 2, -1.55),
    xytext=(bridge_xs[1] - L_b / 2, -1.55),
    arrowprops=dict(arrowstyle="<->", color="black", lw=1.2),
)
ax2.text(
    (bridge_xs[0] + bridge_xs[1]) / 2,
    -1.78,
    r"$\lambda \gtrsim 2\pi r_m$",
    ha="center",
    fontsize=12,
    color="#1f4e79",
)

ax2.text(L_total + 0.2, -gap / 2 - R2, "纤维 A", fontsize=11, va="center")
ax2.text(L_total + 0.2, gap / 2 + R2, "纤维 B", fontsize=11, va="center")

ax2.text(bridge_xs[0] - 0.18, gap / 2 + 0.65, r"$F$", fontsize=13, color="red")
ax2.text(bridge_xs[0] - 0.18, -gap / 2 - 0.85, r"$F$", fontsize=13, color="red")

ax2.set_xlim(-0.3, L_total + 1.2)
ax2.set_ylim(-2.0, 2.0)
ax2.set_aspect("equal")
ax2.axis("off")
ax2.set_title("(b) 侧视：液桥沿轴向断裂为 pendular pearls", fontsize=12)

plt.tight_layout()
plt.savefig(
    r"C:\Users\Yikuan Yan\Github\Claude-Routines\deep-articles\day-006-wet-hair\derivation\figures\fig1_geometry.png",
    dpi=250,
    bbox_inches="tight",
)
plt.close()
print("Fig 1 saved.")
