import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

output_dir = r"C:\Users\Me\Documents\failure_analysis\diagrams"
os.makedirs(output_dir, exist_ok=True)

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 10
plt.rcParams['lines.linewidth'] = 1.5

# ============================================================
# DIAGRAM 1: Free-Body Diagram (Front View)
# ============================================================
fig, ax = plt.subplots(1, 1, figsize=(10, 4))
ax.set_xlim(-1, 11)
ax.set_ylim(-3, 5)
ax.set_aspect('equal')
ax.axis('off')
ax.set_title('Figure 4.1: Free-Body Diagram of the Drive Shaft', fontsize=12, fontweight='bold', pad=15)

shaft_y = 2.0
shaft_left = 1.0
shaft_right = 9.0
bearing_left = 2.0
bearing_right = 8.0

# Shaft body
shaft = patches.FancyBboxPatch((shaft_left, shaft_y - 0.15), shaft_right - shaft_left, 0.3,
                                 boxstyle="round,pad=0.02", facecolor='#D0D0D0', edgecolor='black', linewidth=1.5)
ax.add_patch(shaft)

# Left bearing (triangle)
tri_left = plt.Polygon([[bearing_left - 0.3, shaft_y - 0.15], [bearing_left + 0.3, shaft_y - 0.15], [bearing_left, shaft_y - 0.6]],
                         closed=True, facecolor='#A0A0A0', edgecolor='black', linewidth=1.5)
ax.add_patch(tri_left)

# Right bearing (triangle)
tri_right = plt.Polygon([[bearing_right - 0.3, shaft_y - 0.15], [bearing_right + 0.3, shaft_y - 0.15], [bearing_right, shaft_y - 0.6]],
                          closed=True, facecolor='#A0A0A0', edgecolor='black', linewidth=1.5)
ax.add_patch(tri_right)

# Ground lines under bearings
for bx in [bearing_left, bearing_right]:
    for i in range(4):
        x_offset = -0.25 + i * 0.17
        ax.plot([bx + x_offset, bx + x_offset - 0.12], [shaft_y - 0.6, shaft_y - 0.75], 'k-', linewidth=1)

# Reaction forces (upward arrows)
ax.annotate('', xy=(bearing_left, shaft_y - 0.65), xytext=(bearing_left, shaft_y - 1.5),
            arrowprops=dict(arrowstyle='->', color='green', lw=2))
ax.text(bearing_left - 0.1, shaft_y - 1.8, r'$R_1 = 400$ N', fontsize=10, ha='center', color='green', fontweight='bold')

ax.annotate('', xy=(bearing_right, shaft_y - 0.65), xytext=(bearing_right, shaft_y - 1.5),
            arrowprops=dict(arrowstyle='->', color='green', lw=2))
ax.text(bearing_right + 0.1, shaft_y - 1.8, r'$R_2 = 400$ N', fontsize=10, ha='center', color='green', fontweight='bold')

# Applied load (downward arrow at center)
center = (bearing_left + bearing_right) / 2
ax.annotate('', xy=(center, shaft_y + 0.15), xytext=(center, shaft_y + 1.5),
            arrowprops=dict(arrowstyle='->', color='red', lw=2.5))
ax.text(center, shaft_y + 1.7, r'$W = 800$ N', fontsize=11, ha='center', color='red', fontweight='bold')
ax.text(center, shaft_y + 2.1, '(dynamic load)', fontsize=9, ha='center', color='red')

# Torque arrow (curved)
theta = np.linspace(0.3, 2.8, 50)
r_torque = 0.6
x_torque = center + r_torque * np.cos(theta)
y_torque = shaft_y + 0.5 + r_torque * np.sin(theta)
ax.plot(x_torque, y_torque, 'b-', linewidth=2)
ax.annotate('', xy=(x_torque[-1], y_torque[-1]), xytext=(x_torque[-2], y_torque[-2]),
            arrowprops=dict(arrowstyle='->', color='blue', lw=2))
ax.text(center + 0.9, shaft_y + 1.0, r'$T = 10.2$ N·m', fontsize=10, color='blue', fontweight='bold')

# Dimension line
ax.annotate('', xy=(bearing_left, shaft_y - 2.5), xytext=(bearing_right, shaft_y - 2.5),
            arrowprops=dict(arrowstyle='<->', color='black', lw=1.2))
ax.text(center, shaft_y - 2.8, r'$L = 200$ mm', fontsize=10, ha='center')

# Labels
ax.text(bearing_left, shaft_y - 1.0, 'Bearing A', fontsize=8, ha='center', style='italic')
ax.text(bearing_right, shaft_y - 1.0, 'Bearing B', fontsize=8, ha='center', style='italic')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_4_1_fbd.png'), dpi=200, bbox_inches='tight')
plt.close()

# ============================================================
# DIAGRAM 2: Shaft Geometry (Front View) - Original
# ============================================================
fig, axes = plt.subplots(2, 1, figsize=(10, 6), gridspec_kw={'height_ratios': [1, 1]})

for idx, (ax, title_suffix, d_upper, fillet_r, color) in enumerate([
    (axes[0], 'Original Design', 25, 0.5, '#B0B0B0'),
    (axes[1], 'Redesigned (AISI 4140)', 30, 2.0, '#90C090')
]):
    ax.set_xlim(-1, 12)
    ax.set_ylim(-2, 4)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'Figure 6.{idx+1}: Drive Shaft Geometry — {title_suffix}', fontsize=11, fontweight='bold', pad=10)

    # Lower section (larger diameter)
    d_lower = d_upper + 10
    lower = patches.Rectangle((1, 0), 4, d_lower/20, facecolor=color, edgecolor='black', linewidth=1.5)
    ax.add_patch(lower)
    ax.text(3, -0.5, f'd = {d_lower} mm', fontsize=9, ha='center')

    # Shoulder fillet (simplified as small arc)
    shoulder_x = 5
    # Upper section
    upper = patches.Rectangle((5, 0), 5, d_upper/20, facecolor=color, edgecolor='black', linewidth=1.5)
    ax.add_patch(upper)
    ax.text(7.5, -0.5, f'd = {d_upper} mm', fontsize=9, ha='center')

    # Keyway (small rectangle on top of upper section)
    keyway_x = 8.5
    keyway_w = 0.635
    keyway_h = 0.32
    keyway = patches.Rectangle((keyway_x, d_upper/20), keyway_w, keyway_h, 
                                 facecolor='#FFD0D0', edgecolor='red', linewidth=1.5, linestyle='--')
    ax.add_patch(keyway)
    ax.text(keyway_x + keyway_w/2, d_upper/20 + keyway_h + 0.15, 'Keyway', fontsize=8, ha='center', color='red')

    # Fillet radius indicator
    ax.annotate(f'r = {fillet_r} mm', xy=(shoulder_x, d_upper/40), xytext=(shoulder_x + 0.8, 1.2),
                fontsize=9, color='darkblue', fontweight='bold',
                arrowprops=dict(arrowstyle='->', color='darkblue', lw=1.2))

    # Break location (red X) - only for original
    if idx == 0:
        ax.plot(keyway_x + keyway_w/2, d_upper/20 + keyway_h/2, 'rx', markersize=15, markeredgewidth=3)
        ax.text(keyway_x + keyway_w/2 + 0.5, d_upper/20 + keyway_h/2 + 0.3, 'BREAK\nLOCATION', 
                fontsize=8, color='red', fontweight='bold', ha='left')

    # Bearing locations
    for bx, label in [(2, 'Bearing A'), (8, 'Bearing B')]:
        ax.plot([bx, bx], [-0.1, -0.3], 'k-', linewidth=1.5)
        ax.text(bx, -0.6, label, fontsize=7, ha='center', style='italic')

    # Length dimension
    ax.annotate('', xy=(1, -1.2), xytext=(10, -1.2),
                arrowprops=dict(arrowstyle='<->', color='black', lw=1))
    ax.text(5.5, -1.5, 'Total Length ≈ 300 mm', fontsize=9, ha='center')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_6_1_shaft_geometry.png'), dpi=200, bbox_inches='tight')
plt.close()

# ============================================================
# DIAGRAM 3: Keyway Cross-Section (Top View)
# ============================================================
fig, axes = plt.subplots(1, 2, figsize=(10, 5))

for idx, (ax, title, Kt_val, r_val) in enumerate([
    (axes[0], 'Original (r = 0.5 mm)', 2.5, 0.5),
    (axes[1], 'Redesigned (r = 2.0 mm)', 1.5, 2.0)
]):
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'Figure 3.{idx+1}: Keyway Cross-Section\n{title}', fontsize=10, fontweight='bold')

    # Shaft cross-section (circle)
    circle = plt.Circle((0, 0), 1.25, facecolor='#E8E8E8', edgecolor='black', linewidth=2)
    ax.add_patch(circle)

    # Keyway slot
    kw_w = 0.32
    kw_h = 0.16
    keyway = patches.Rectangle((-kw_w/2, 1.25 - kw_h), kw_w, kw_h,
                                 facecolor='#FFD0D0', edgecolor='red', linewidth=1.5)
    ax.add_patch(keyway)

    # Stress concentration zone (hot spot at keyway corner)
    theta_sc = np.linspace(0, np.pi/2, 30)
    r_sc = 0.15
    x_sc = -kw_w/2 + r_sc * np.cos(theta_sc)
    y_sc = 1.25 - kw_h + r_sc * np.sin(theta_sc)
    ax.plot(x_sc, y_sc, 'r-', linewidth=3, alpha=0.7)

    # Crack initiation point
    ax.plot(-kw_w/2, 1.25 - kw_h, 'r*', markersize=15, markeredgewidth=2)
    ax.annotate('Crack\nInitiation', xy=(-kw_w/2, 1.25 - kw_h), xytext=(-1.2, 0.8),
                fontsize=8, color='red', fontweight='bold',
                arrowprops=dict(arrowstyle='->', color='red', lw=1.2))

    # Stress concentration label
    ax.text(0, -1.5, f'$K_t = {Kt_val}$', fontsize=12, ha='center', color='darkred', fontweight='bold')
    ax.text(0, -1.8, f'Notch radius r = {r_val} mm', fontsize=9, ha='center')

    # Diameter dimension
    ax.annotate('', xy=(-1.25, -0.5), xytext=(1.25, -0.5),
                arrowprops=dict(arrowstyle='<->', color='black', lw=1))
    ax.text(0, -0.7, 'd = 25 mm', fontsize=9, ha='center')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_3_1_keyway_cross_section.png'), dpi=200, bbox_inches='tight')
plt.close()

# ============================================================
# DIAGRAM 4: Fracture Surface (Isometric-style)
# ============================================================
fig, ax = plt.subplots(1, 1, figsize=(7, 6))
ax.set_xlim(-3, 3)
ax.set_ylim(-3, 3)
ax.set_aspect('equal')
ax.axis('off')
ax.set_title('Figure 3.2: Fracture Surface Detail\n(End View of Broken Shaft)', fontsize=11, fontweight='bold', pad=15)

# Outer circle (shaft cross-section)
r_shaft = 2.0
circle = plt.Circle((0, 0), r_shaft, facecolor='#F0F0F0', edgecolor='black', linewidth=2)
ax.add_patch(circle)

# Keyway slot at top
kw_w = 0.65
kw_h = 0.32
keyway = patches.Rectangle((-kw_w/2, r_shaft - kw_h), kw_w, kw_h,
                             facecolor='#FFD0D0', edgecolor='red', linewidth=1.5)
ax.add_patch(keyway)
ax.text(0, r_shaft + 0.2, 'Keyway', fontsize=9, ha='center', color='red', fontweight='bold')

# Beach marks (concentric arcs from keyway corner)
for i, r_beach in enumerate([0.3, 0.6, 0.9, 1.2, 1.5, 1.7]):
    theta_start = np.pi * 0.15
    theta_end = np.pi * 0.85
    theta = np.linspace(theta_start, theta_end, 50)
    x_beach = -kw_w/2 + r_beach * np.cos(theta)
    y_beach = r_shaft - kw_h + r_beach * np.sin(theta) * (-1)
    
    # Only draw arcs that stay within the shaft circle
    mask = x_beach**2 + y_beach**2 < r_shaft**2
    x_masked = x_beach[mask]
    y_masked = y_beach[mask]
    if len(x_masked) > 2:
        alpha_val = 0.3 + 0.1 * i
        ax.plot(x_masked, y_masked, 'b-', linewidth=1.2, alpha=alpha_val)

# Crack initiation point
ax.plot(-kw_w/2, r_shaft - kw_h, 'r*', markersize=20, markeredgewidth=2, zorder=5)
ax.annotate('Crack Origin\n(Stress Concentration)', xy=(-kw_w/2, r_shaft - kw_h), xytext=(-2.5, 1.5),
            fontsize=9, color='red', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='red', lw=1.5))

# Final overload zone (rough area at bottom-right)
theta_ol = np.linspace(-np.pi/3, -np.pi/6, 20)
r_ol = r_shaft * 0.85
x_ol = r_ol * np.cos(theta_ol)
y_ol = r_ol * np.sin(theta_ol)
ax.fill(x_ol, y_ol, color='#D0A0A0', alpha=0.5, edgecolor='brown', linewidth=1.5, linestyle='--')
ax.text(1.5, -1.5, 'Final Overload\nZone (rough)', fontsize=8, ha='center', color='brown', fontweight='bold')

# Arrow showing crack propagation direction
theta_arrow = np.linspace(-0.5, -1.5, 30)
r_arrow = 1.4
x_arrow = -kw_w/2 + r_arrow * np.cos(theta_arrow)
y_arrow = r_shaft - kw_h - r_arrow * np.abs(np.sin(theta_arrow))
mask = x_arrow**2 + y_arrow**2 < r_shaft**2
if np.any(mask):
    ax.annotate('', xy=(x_arrow[mask][-1], y_arrow[mask][-1]), xytext=(x_arrow[mask][0], y_arrow[mask][0]),
                arrowprops=dict(arrowstyle='->', color='blue', lw=1.5, connectionstyle='arc3,rad=0.3'))
    ax.text(-0.3, 0.3, 'Crack\nPropagation', fontsize=8, ha='center', color='blue', style='italic')

# Legend
ax.text(0, -2.7, 'Beach marks indicate progressive crack growth over time', fontsize=8, ha='center', style='italic')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_3_2_fracture_surface.png'), dpi=200, bbox_inches='tight')
plt.close()

# ============================================================
# DIAGRAM 5: Stress Concentration Comparison
# ============================================================
fig, axes = plt.subplots(1, 2, figsize=(11, 4))

for idx, (ax, title, r_val, Kt_val, color) in enumerate([
    (axes[0], 'Original: Sharp Corner\nr = 0.5 mm, Kt = 2.5', 0.5, 2.5, '#FFB0B0'),
    (axes[1], 'Redesigned: Generous Fillet\nr = 2.0 mm, Kt = 1.5', 2.0, 1.5, '#B0FFB0')
]):
    ax.set_xlim(-1, 6)
    ax.set_ylim(-1, 4)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title, fontsize=10, fontweight='bold')

    # Shaft sections
    d_upper = 1.2
    d_lower = 1.8
    
    # Lower section
    lower = patches.Rectangle((0, 0), 2.5, d_lower, facecolor='#D0D0D0', edgecolor='black', linewidth=1.5)
    ax.add_patch(lower)
    
    # Upper section
    upper = patches.Rectangle((2.5, 0), 3, d_upper, facecolor='#D0D0D0', edgecolor='black', linewidth=1.5)
    ax.add_patch(upper)

    # Fillet/shoulder detail
    if idx == 0:  # Sharp corner
        ax.plot([2.5, 2.5], [d_upper, d_lower], 'r-', linewidth=3)
        ax.annotate('Sharp corner\n(stress riser)', xy=(2.5, (d_upper + d_lower)/2), xytext=(4, 3),
                    fontsize=8, color='red', fontweight='bold',
                    arrowprops=dict(arrowstyle='->', color='red', lw=1.2))
    else:  # Generous fillet
        theta_fillet = np.linspace(0, np.pi/2, 30)
        x_fillet = 2.5 + r_val * np.cos(theta_fillet)
        y_fillet = d_upper + r_val * np.sin(theta_fillet)
        mask = (x_fillet >= 2.5) & (x_fillet <= 2.5 + r_val) & (y_fillet >= d_upper) & (y_fillet <= d_lower)
        ax.plot(x_fillet[mask], y_fillet[mask], 'g-', linewidth=3)
        ax.annotate(f'Fillet r = {r_val} mm\n(smooth transition)', xy=(2.5 + r_val/2, d_upper + r_val/2), 
                    xytext=(4, 3), fontsize=8, color='green', fontweight='bold',
                    arrowprops=dict(arrowstyle='->', color='green', lw=1.2))

    # Stress flow lines
    for y_offset in [0.3, 0.6, 0.9]:
        x_flow = np.linspace(0.5, 5, 50)
        if idx == 0:
            y_flow = np.where(x_flow < 2.5, y_offset + 0.1 * np.sin(x_flow * 3),
                              y_offset + 0.1 * np.sin(x_flow * 3) + 0.3 * np.exp(-2 * (x_flow - 2.5)))
        else:
            y_flow = y_offset + 0.05 * np.sin(x_flow * 2)
        ax.plot(x_flow, y_flow, 'b-', linewidth=0.8, alpha=0.4)

    # Kt label
    ax.text(2.5, -0.5, f'$K_t = {Kt_val}$', fontsize=14, ha='center', color='darkred', fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_5_1_stress_concentration.png'), dpi=200, bbox_inches='tight')
plt.close()

# ============================================================
# DIAGRAM 6: Original vs Redesign Comparison Table-Figure
# ============================================================
fig, ax = plt.subplots(1, 1, figsize=(10, 5))
ax.axis('off')
ax.set_title('Figure 6.3: Design Comparison — Original vs. Redesigned Shaft', fontsize=12, fontweight='bold', pad=20)

table_data = [
    ['Parameter', 'Original', 'Redesigned', 'Improvement'],
    ['Material', 'AISI 1045 CD', 'AISI 4140 Q&T', 'Higher strength'],
    ['Ultimate Strength (Sut)', '625 MPa', '750 MPa', '+20%'],
    ['Yield Strength (Sy)', '530 MPa', '650 MPa', '+23%'],
    ['Shaft Diameter (d)', '25 mm', '30 mm', '+20%'],
    ['Keyway/Shoulder Radius (r)', '0.5 mm', '2.0 mm', '+300%'],
    ['Stress Concentration (Kt)', '2.5', '1.5', '-40%'],
    ['Nominal Bending Stress', '26.1 MPa', '15.0 MPa', '-42%'],
    ['Fatigue Limit (Se)', '178 MPa', '240 MPa', '+35%'],
    ['Factor of Safety (FOS)', '~3.0', '>5.0', '+67%'],
    ['Expected Life', '3–5 years', '>15 years', '3–5× longer'],
    ['Surface Treatment', 'None', 'Shot Peening', 'New feature'],
]

table = ax.table(cellText=table_data[1:], colLabels=table_data[0],
                  cellLoc='center', loc='center', colWidths=[0.28, 0.22, 0.22, 0.22])
table.auto_set_font_size(False)
table.set_fontsize(9)
table.scale(1, 1.6)

# Style header
for j in range(4):
    table[0, j].set_facecolor('#4472C4')
    table[0, j].set_text_props(color='white', fontweight='bold')

# Alternate row colors
for i in range(1, len(table_data)):
    for j in range(4):
        if i % 2 == 0:
            table[i, j].set_facecolor('#E8F0FE')
        else:
            table[i, j].set_facecolor('#FFFFFF')
        if j == 3 and i > 0:
            table[i, j].set_text_props(color='green', fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_6_3_comparison.png'), dpi=200, bbox_inches='tight')
plt.close()

print("All 6 diagrams generated successfully in:", output_dir)
print("Files created:")
for f in sorted(os.listdir(output_dir)):
    print("  -", f)
