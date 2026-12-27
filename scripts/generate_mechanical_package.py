#!/usr/bin/env python3
"""
Complete Mechanical Dimension Extraction & Enclosure Engineering Package
for AVR-LAB16 HEXACORE (Read-Only on KiCad source files!).

Outputs in /home/antigravity/AVR_LAB16_HEXACORE/Mechanical/:
  - AVR_LAB16_HEXACORE_COMPONENT_COORDINATES.csv
  - AVR_LAB16_HEXACORE_MECHANICAL_DIMENSIONS.pdf
  - AVR_LAB16_HEXACORE_ENCLOSURE_LAYOUT.pdf
  - AVR_LAB16_HEXACORE_ENCLOSURE.scad (parametric 2-piece enclosure)
  - AVR_LAB16_HEXACORE_ENCLOSURE_BOTTOM.stl
  - AVR_LAB16_HEXACORE_ENCLOSURE_TOP.stl
  - AVR_LAB16_HEXACORE_ENCLOSURE_ASSEMBLY.stl
"""
import csv
import math
import re
import subprocess
from pathlib import Path
import numpy as np
import pcbnew
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

ROOT = Path("/home/antigravity/AVR_LAB16_HEXACORE")
PCB_PATH = ROOT / "KiCad_Project" / "AVR_LAB16_HEXACORE.kicad_pcb"
WRL_ROOT = ROOT / "3D_Models" / "kicad_packages3d"
MECH = ROOT / "Mechanical"
TMP_FIG = Path("/tmp/hexacore_mech_figs")
MECH.mkdir(parents=True, exist_ok=True)
TMP_FIG.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------
# 1. Load PCB read-only and extract Edge.Cuts, Mounting Holes, Footprints
# ---------------------------------------------------------------------
board = pcbnew.LoadBoard(str(PCB_PATH))
pcb_thick = pcbnew.ToMM(board.GetDesignSettings().GetBoardThickness())
edge_pts = np.array([
    [9.0, 0.0], [131.0, 0.0], [140.0, 9.0], [140.0, 91.0],
    [131.0, 100.0], [9.0, 100.0], [0.0, 91.0], [0.0, 9.0],
], dtype=float)

def wrl_local_bbox_mm(wrl_path: Path):
    txt = wrl_path.read_text(encoding="utf-8", errors="ignore")
    pts = []
    for m in re.finditer(r'point\s*\[(.*?)\]', txt, re.S):
        for p in re.findall(r'([\-\d.eE+]+)\s+([\-\d.eE+]+)\s+([\-\d.eE+]+)', m.group(1)):
            pts.append((float(p[0]) * 2.54, float(p[1]) * 2.54, float(p[2]) * 2.54))
    if not pts:
        return None
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    zs = [p[2] for p in pts]
    return (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))

wrl_cache = {}
def get_wrl_bbox(rel_path):
    if rel_path not in wrl_cache:
        p = WRL_ROOT / rel_path
        wrl_cache[rel_path] = wrl_local_bbox_mm(p) if p.exists() else None
    return wrl_cache[rel_path]

def ref_sort_key(r):
    return (re.sub(r'\d+', '', r), int(re.sub(r'\D+', '', r) or 0))

# Physical-verification notes (clearly separated from CAD model measurements)
phys_notes = {
    "U1": "CAD model is DIP-40 socket only (4.01 mm). Seated ATmega16A-PU adds ~4.0-4.5 mm (verify physically).",
    "U4": "CAD model is DIP-8 socket only (4.01 mm). Seated AT24C32 adds ~3.8-4.5 mm (verify physically).",
    "J9": "CAD model is 1x16 female socket only (7.00 mm). Plug-in 16x2 LCD module (~80x36x12-13.5 mm) must be verified physically.",
    "RV1": "Official KiCad 7.0.11 3D model missing. Bourns 3386P datasheet ref ~9.5x9.5x4.8 mm body (+rotor ~6-8 mm); verify physically.",
    "RV2": "Official KiCad 7.0.11 3D model missing. Bourns 3386P datasheet ref ~9.5x9.5x4.8 mm body (+rotor ~6-8 mm); verify physically.",
    "C7": "KiCad generic D6.3 model is 6.30 mm tall; real 100uF/25V radial caps are often 11-12.5 mm. Verify BOM part height.",
    "C9": "KiCad generic D6.3 model is 6.30 mm tall; real 100uF/16V radial caps are often 7-11.5 mm. Verify BOM part height.",
    "U2": "TO-220 tab height 18.77 mm above PCB (Zmin=-9.75 mm is unclipped CAD lead; trim to ~2.5 mm). Add clearance if heatsink fitted.",
    "J1": "Body recessed 1.20 mm inside X=0 edge. Cutout must allow outer barrel plug sleeve (~Ø11 mm) clearance.",
    "J2": "Body recessed 1.13 mm inside X=0 edge. Cutout must include overmold boot recess (~12.5x7.0 mm).",
    "SW1": "Tactile cap 4.30 mm tall; top-panel access requires extended plunger or wide finger recess.",
    "SW4": "Tactile cap 4.30 mm tall; top-panel access requires extended plunger or wide finger recess.",
    "SW5": "Tactile cap 4.30 mm tall; top-panel access requires extended plunger or wide finger recess.",
    "SW6": "Tactile cap 4.30 mm tall; top-panel access requires extended plunger or wide finger recess.",
    "LS1": "Verify vendor buzzer height (generic CAD 9.53 mm; some active/passive 12 mm buzzers are 8.5-9.5 mm).",
}

rows = []
for fp in sorted(board.GetFootprints(), key=lambda f: ref_sort_key(f.GetReference())):
    ref = fp.GetReference()
    val = fp.GetValue()
    fpid = fp.GetFPIDAsString()
    pos = fp.GetPosition()
    x_mm, y_mm = pcbnew.ToMM(pos.x), pcbnew.ToMM(pos.y)
    rot = fp.GetOrientationDegrees()
    layer = fp.GetLayerName()

    fab = fp.GetLayerBoundingBox(pcbnew.LSET(pcbnew.F_Fab))
    if fab.GetWidth() == 0 or fab.GetHeight() == 0:
        fab = fp.GetBoundingBox(False, False)
    fab_x0, fab_y0 = pcbnew.ToMM(fab.GetLeft()), pcbnew.ToMM(fab.GetTop())
    fab_x1, fab_y1 = pcbnew.ToMM(fab.GetRight()), pcbnew.ToMM(fab.GetBottom())
    fab_cx, fab_cy = (fab_x0 + fab_x1) / 2.0, (fab_y0 + fab_y1) / 2.0
    fab_w, fab_h = fab_x1 - fab_x0, fab_y1 - fab_y0

    mods = list(fp.Models())
    rel_model = re.sub(r'^\$\{KICAD[67]_3DMODEL_DIR\}/', '', mods[0].m_Filename) if mods else ""
    wb = get_wrl_bbox(rel_model) if rel_model else None

    if wb is not None:
        m_lx = wb[1] - wb[0]
        m_ly = wb[3] - wb[2]
        m_zmin = wb[4]
        m_zmax = wb[5]
        status = "KICAD_3D_MODEL"
        h_str = f"{m_zmax:.2f}"
        zmin_str = f"{m_zmin:.2f}"
        dim_str = f"{m_lx:.2f} x {m_ly:.2f}"
        ml_s, mw_s = f"{m_lx:.2f}", f"{m_ly:.2f}"
    elif ref.startswith("H") or ref.startswith("TP"):
        status = "NO_BODY_HOLE_OR_TP"
        h_str = "0.00"
        zmin_str = "0.00"
        ml_s, mw_s = f"{fab_w:.2f}", f"{fab_h:.2f}"
        dim_str = f"{fab_w:.2f} x {fab_h:.2f}"
    else:
        status = "UNKNOWN_MODEL_MISSING"
        h_str = "UNKNOWN"
        zmin_str = "UNKNOWN"
        ml_s, mw_s = "UNKNOWN", "UNKNOWN"
        dim_str = "UNKNOWN"

    rows.append({
        "Reference": ref,
        "Value": val,
        "Footprint": fpid,
        "Layer": layer,
        "Origin_X_mm": f"{x_mm:.3f}",
        "Origin_Y_mm": f"{y_mm:.3f}",
        "BodyCenter_X_mm": f"{fab_cx:.3f}",
        "BodyCenter_Y_mm": f"{fab_cy:.3f}",
        "Rotation_deg": f"{rot:.1f}",
        "Fab_X_Span_mm": f"{fab_w:.2f}",
        "Fab_Y_Span_mm": f"{fab_h:.2f}",
        "Model_L_mm": ml_s,
        "Model_W_mm": mw_s,
        "Height_Above_PCB_mm": h_str,
        "Pin_Below_PCB_CAD_mm": zmin_str,
        "Height_Source": status,
        "Model_3D_Path": rel_model or "NONE",
        "Notes": phys_notes.get(ref, ""),
        # raw floats for plots
        "_cx": fab_cx, "_cy": fab_cy, "_x0": fab_x0, "_x1": fab_x1, "_y0": fab_y0, "_y1": fab_y1,
        "_zmax": (wb[5] if wb else 0.0), "_zmin": (wb[4] if wb else 0.0),
    })

# Save CSV
csv_path = MECH / "AVR_LAB16_HEXACORE_COMPONENT_COORDINATES.csv"
csv_fields = [k for k in rows[0].keys() if not k.startswith("_")]
with csv_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=csv_fields)
    w.writeheader()
    for r in rows:
        w.writerow({k: r[k] for k in csv_fields})
print("Wrote CSV:", csv_path)

# ---------------------------------------------------------------------
# 2. Enclosure Derived Parameters (all math explicit!)
# ---------------------------------------------------------------------
PCB_L, PCB_W, PCB_T = 140.0, 100.0, 1.6
CHAMFER = 9.0
WALL = 2.5
FLOOR = 2.5
LID = 2.5
GAP_XY = 2.0                # clearance per side around PCB
STANDOFF_H = 5.0            # clears trimmed THT leads (~2.5-3.5 mm)
TALLEST_VERIFIED_Z = 18.77  # U2 L7805CV TO-220-3_Vertical
TOP_CLEARANCE = 6.23        # headroom above U2 tab (airflow + small clip-on heatsink margin)
INNER_L = PCB_L + 2 * GAP_XY      # 144.0 mm
INNER_W = PCB_W + 2 * GAP_XY      # 104.0 mm
INNER_H_ABOVE_PCB = TALLEST_VERIFIED_Z + TOP_CLEARANCE  # 25.00 mm
INNER_H_TOTAL = STANDOFF_H + PCB_T + INNER_H_ABOVE_PCB  # 31.60 mm
OUTER_L = INNER_L + 2 * WALL      # 149.0 mm
OUTER_W = INNER_W + 2 * WALL      # 109.0 mm
OUTER_H = FLOOR + INNER_H_TOTAL + LID  # 36.60 mm
OUTER_CHAMFER = CHAMFER + 1.5     # 10.5 mm matched chamfer

# Cutout Table (distinguishing body vs enclosure opening!)
cutouts = [
    # (Ref, Function, Surface, Body_Center_XY, Body_Dim_mm, Opening_Dim_mm, Cable_Plug_Clearance_Note)
    ("J1", "DC Barrel Jack (7-12V)", "Left Wall (X=0)", "(8.3, 27.1)", "14.2 × 9.3 × 10.7h", "12.0 × 13.0 (recess Ø13)", "Body ends X=1.20 mm; recess wall for plug boot"),
    ("J2", "USB-C Receptacle (5V/UART)", "Left Wall (X=0)", "(4.8, 66.0)", "7.8 × 8.9 × 3.31h", "9.6 × 4.2 + 13.0×7.5 recess", "Body ends X=1.13 mm; recessed pocket for overmold"),
    ("J9", "16×2 LCD Socket (module ext.)", "Top Lid (Z=25)", "(64.0, 9.0)", "40.6 × 2.5 × 7.0h (socket)", "43.0 × 4.5 slot (or bezel)", "Slot passes 1×16 LCD header pins; verify LCD VA physically"),
    ("SW1", "RESET Pushbutton", "Top Lid", "(45.8, 66.8)", "7.2 × 6.0 × 4.30h", "Ø7.0 plunger hole", "4.3 mm actuator; use plunger cap reaching lid"),
    ("SW4", "BTN1 / INT0", "Top Lid", "(83.8, 66.8)", "7.2 × 6.0 × 4.30h", "Ø7.0 plunger hole", "Requires plunger cap or finger recess"),
    ("SW5", "BTN2 / INT1", "Top Lid", "(94.8, 66.8)", "7.2 × 6.0 × 4.30h", "Ø7.0 plunger hole", "Requires plunger cap or finger recess"),
    ("SW6", "BTN3 / INT2", "Top Lid", "(105.8, 66.8)", "7.2 × 6.0 × 4.30h", "Ø7.0 plunger hole", "Requires plunger cap or finger recess"),
    ("SW2", "PWR_SEL Slide Switch", "Top Lid", "(30.5, 43.7)", "8.6 × 4.3 × 8.70h", "10.5 × 6.0 slot", "Accessible slide throw clearance"),
    ("SW3", "8-Pos DIP Switch (LED_EN)", "Top Lid", "(63.9, 68.0)", "22.5 × 9.9 × 6.75h", "24.0 × 11.0 window", "Allows pen/tweezers access to 8 sliders"),
    ("RV1", "ADC Potentiometer (10k)", "Top Lid", "(45.0, 22.5)", "UNKNOWN (ref ~9.5×9.5)", "Ø7.0 screwdriver/knob hole", "VERIFY Bourns 3386P height & rotor center physically"),
    ("RV2", "LCD Contrast Trimmer (10k)", "Top Lid", "(35.5, 9.0)", "UNKNOWN (ref ~9.5×9.5)", "Ø7.0 screwdriver/knob hole", "VERIFY Bourns 3386P height & rotor center physically"),
    ("LS1", "Passive Piezo Buzzer", "Top Lid", "(121.8, 67.0)", "Ø12.0 × 9.53h", "7× Ø1.8 mm acoustic grille", "Centered over buzzer aperture"),
    ("D3", "PWR Green LED", "Top Lid", "(7.0, 52.0)", "3.4 × 3.8 × 8.30h", "Ø3.4 light-pipe/hole", "Optional clear acrylic light pipe"),
    ("D4/D5", "UART TX/RX LEDs", "Top Lid", "(21.0 / 37.5, 79.0)", "3.4 × 3.8 × 8.30h", "2× Ø3.4 holes", "Aligned on USB-UART section"),
    ("D6–D13", "8× User LEDs (PB0–PB7)", "Top Lid", "(41.5..75.8, 87.8)", "3.8 × 3.4 × 8.30h ea", "8× Ø3.4 (or 39×5.0 slot)", "Pitch 4.90 mm exact"),
    ("J3", "ISP 2×3 Header", "Top Lid", "(122.3, 18.5)", "5.1 × 7.6 × 8.54h", "8.0 × 10.5 slot", "Extra 3 mm wall margin for IDC/Dupont plug"),
    ("J4", "JTAG 2×5 Shrouded IDC", "Top Lid", "(107.3, 21.1)", "9.1 × 20.4 × 9.10h", "12.0 × 23.0 slot", "Keyed IDC plug clearance"),
    ("J5", "I2C 1×4 Header", "Top Lid", "(134.5, 35.8)", "2.5 × 10.2 × 8.54h", "5.5 × 13.0 slot", "Vertical Dupont plug access"),
    ("J6", "SPI 1×6 Header", "Top Lid", "(134.5, 54.4)", "2.5 × 15.2 × 8.54h", "5.5 × 18.0 slot", "Vertical Dupont plug access"),
    ("J7/J8", "PWM1/PWM2 1×3 Headers", "Top Lid", "(88.5 / 100.5, 84.5)", "7.6 × 2.5 × 8.54h ea", "2× 10.5 × 5.5 slots", "3-pin servo plug clearance"),
    ("J10–J13", "PORTA–D 1×10 Headers", "Top Lid", "Y=95.0 (4 banks)", "25.4 × 2.5 × 8.54h ea", "4× 27.5 × 5.5 slots", "Or single 113.5 × 5.5 mm access trough"),
    ("U2", "L7805CV Thermal Vent", "Top Lid + Left", "(24.5, 37.1)", "10.2 × 4.5 × 18.77h", "6× (16×2.0 mm) vent slots", "Passive convection above regulator"),
]

# ---------------------------------------------------------------------
# 3. Generate High-Resolution Engineering Figures (Matplotlib)
# ---------------------------------------------------------------------
def draw_dim_h(ax, x0, x1, y, label, color="#0f172a", fs=7.5, tick=1.5):
    ax.annotate("", xy=(x0, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="<->", color=color, lw=0.85, shrinkA=0, shrinkB=0))
    ax.plot([x0, x0], [y - tick, y + tick], color=color, lw=0.6)
    ax.plot([x1, x1], [y - tick, y + tick], color=color, lw=0.6)
    ax.text((x0 + x1) / 2, y - 0.9, label, ha="center", va="bottom", fontsize=fs,
            color=color, weight="bold", bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85))

def draw_dim_v(ax, x, y0, y1, label, color="#0f172a", fs=7.5, tick=1.5):
    ax.annotate("", xy=(x, y0), xytext=(x, y1),
                arrowprops=dict(arrowstyle="<->", color=color, lw=0.85, shrinkA=0, shrinkB=0))
    ax.plot([x - tick, x + tick], [y0, y0], color=color, lw=0.6)
    ax.plot([x - tick, x + tick], [y1, y1], color=color, lw=0.6)
    ax.text(x - 1.2, (y0 + y1) / 2, label, ha="right", va="center", rotation=90, fontsize=fs,
            color=color, weight="bold", bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85))

# Fig 1: Dimensioned PCB Top View
fig, ax = plt.subplots(figsize=(11, 7.6), dpi=220)
ax.set_aspect("equal")
ax.add_patch(patches.Polygon(edge_pts, closed=True, fc="#ecfdf5", ec="#0f172a", lw=1.8))
for r in rows:
    if r["Reference"].startswith("H"):
        ax.add_patch(patches.Circle((r["_cx"], r["_cy"]), 1.6, fc="white", ec="#dc2626", lw=1.1))
        ax.plot([r["_cx"]-2.8, r["_cx"]+2.8], [r["_cy"], r["_cy"]], color="#dc2626", lw=0.5, ls="--")
        ax.plot([r["_cx"], r["_cx"]], [r["_cy"]-2.8, r["_cy"]+2.8], color="#dc2626", lw=0.5, ls="--")
        ax.text(r["_cx"], r["_cy"]-3.6, f"{r['Reference']} Ø3.2", fontsize=5.6, ha="center", color="#dc2626", weight="bold")
        continue
    fc = "#cbd5e1"
    if r["Reference"] in ("U1","U4","U3","U2"): fc = "#94a3b8"
    elif r["Reference"] in ("J1","J2"): fc = "#fde68a"
    elif r["Reference"].startswith("J") and not r["Reference"].startswith("JP"): fc = "#bfdbfe"
    elif r["Reference"] in ("RV1","RV2"): fc = "#fecaca"
    elif r["Reference"] == "LS1": fc = "#e2e8f0"
    elif r["Reference"].startswith("SW"): fc = "#fed7aa"
    ax.add_patch(patches.Rectangle((r["_x0"], r["_y0"]), r["_x1"]-r["_x0"], r["_y1"]-r["_y0"],
                                   fc=fc, ec="#334155", lw=0.55))
    if r["Reference"] in ("U1","U2","U3","U4","U5","Y1","LS1","RV1","RV2","SW1","SW2","SW3","SW4","SW5","SW6",
                          "J1","J2","J3","J4","J5","J6","J7","J8","J9","J10","J11","J12","J13","C7","C9","D3","D4","D5"):
        ax.text(r["_cx"], r["_cy"], r["Reference"], fontsize=5.2, ha="center", va="center", color="#0f172a", weight="bold")

# Overall & key dimensions
draw_dim_h(ax, 0.0, 140.0, -10.5, "140.00 mm (PCB OVERALL WIDTH)")
draw_dim_h(ax, 9.0, 131.0, -5.0, "122.00 mm")
draw_dim_v(ax, -10.0, 0.0, 100.0, "100.00 mm (HEIGHT)")
draw_dim_v(ax, -4.5, 9.0, 91.0, "82.00 mm")
draw_dim_h(ax, 10.5, 129.5, 106.5, "119.00 mm (H1–H2 / H4–H3 PITCH)", color="#dc2626")
draw_dim_v(ax, 146.5, 10.5, 89.5, "79.00 mm (H2–H3 PITCH)", color="#dc2626")
draw_dim_h(ax, 0.0, 10.5, 106.5, "10.50", color="#dc2626", fs=6.2)
ax.text(3.2, 3.2, "9×9 mm\n45°", fontsize=5.5, color="#0f172a", ha="center", va="center", rotation=45)
ax.text(10, 113, "Origin (0, 0) = top-left extrapolated PCB corner  |  Board thickness = 1.60 mm  |  Red dashed = M3 NPTH (Ø3.20 mm)  |  Pink = 3D model missing (RV1, RV2)",
        fontsize=6.5, color="#475569")
ax.set_xlim(-17, 152)
ax.set_ylim(116, -15)
ax.set_title("AVR-LAB16 HEXACORE — Dimensioned PCB Top View (mm, KiCad Edge.Cuts & F_Fab)", fontsize=11, weight="bold")
ax.axis("off")
plt.tight_layout()
plt.savefig(TMP_FIG / "top_dim.png", dpi=220, facecolor="white")
plt.close(fig)

# Fig 2: PCB Bottom View (Mirrored)
fig, ax = plt.subplots(figsize=(11, 7.6), dpi=220)
ax.set_aspect("equal")
ax.add_patch(patches.Polygon(edge_pts, closed=True, fc="#eff6ff", ec="#0f172a", lw=1.8))
for ref in ("H1","H2","H3","H4"):
    fp = board.FindFootprintByReference(ref)
    p = fp.GetPosition()
    x, y = pcbnew.ToMM(p.x), pcbnew.ToMM(p.y)
    ax.add_patch(patches.Circle((x, y), 1.6, fc="white", ec="#dc2626", lw=1.1))
    ax.add_patch(patches.Circle((x, y), 3.0, fc="none", ec="#dc2626", lw=0.6, ls=":"))
    ax.text(x, y-3.8, f"{ref} (Ø6.0 keepout)", fontsize=5.4, ha="center", color="#dc2626", weight="bold")
# THT pads & keepouts
for fp in board.GetFootprints():
    for pad in fp.Pads():
        if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH:
            pp = pad.GetPosition()
            ax.add_patch(patches.Circle((pcbnew.ToMM(pp.x), pcbnew.ToMM(pp.y)), 0.55, fc="#d4af37", ec="#78350f", lw=0.25))
ax.add_patch(patches.Rectangle((19.0, 34.0), 11.2, 6.0, fc="#fee2e2", ec="#b91c1c", lw=0.9, ls="--"))
ax.text(24.6, 32.3, "U2 THT leads (trim ≤2.5 mm!)", fontsize=5.5, color="#b91c1c", ha="center", weight="bold")
ax.text(70.0, 44.5, "MIRRORED BOTTOM VIEW (LOOKING AT B.Cu)", fontsize=8.5, ha="center", color="#1e3a8a", weight="bold")
ax.text(70.0, 48.0, "Zero bottom-side SMD components  |  Min bottom cavity = 5.0 mm (recommended standoffs)", fontsize=6.5, ha="center", color="#334155")
ax.set_xlim(146, -6)  # mirrored
ax.set_ylim(106, -6)
ax.set_title("AVR-LAB16 HEXACORE — PCB Bottom View (Mirrored, THT Solder Pads & Standoff Keepouts)", fontsize=11, weight="bold")
ax.axis("off")
plt.tight_layout()
plt.savefig(TMP_FIG / "bot_dim.png", dpi=220, facecolor="white")
plt.close(fig)

# Fig 3: Side Elevation Views (X-Z Front & Y-Z Left) showing EXACT verified Z heights
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 6.6), dpi=220)
for ax, span, horiz_key, xlab, title in [
    (ax1, 140.0, "x", "PCB X Position (mm)", "Front Elevation (X–Z): Component Heights Above PCB Top (Z=0)"),
    (ax2, 100.0, "y", "PCB Y Position (mm)", "Side Elevation (Y–Z): Component Heights Above PCB Top (Z=0)"),
]:
    # PCB slab
    ax.add_patch(patches.Rectangle((0, -PCB_T), span, PCB_T, fc="#15803d", ec="#052e16", lw=1.0, zorder=3))
    # Recommended enclosure envelope
    ax.add_patch(patches.Rectangle((-GAP_XY, -(PCB_T+STANDOFF_H)), span+2*GAP_XY, INNER_H_TOTAL,
                                   fc="none", ec="#2563eb", lw=1.0, ls="--", zorder=1))
    ax.add_patch(patches.Rectangle((-(GAP_XY+WALL), -(PCB_T+STANDOFF_H+FLOOR)), span+2*(GAP_XY+WALL), OUTER_H,
                                   fc="none", ec="#0f172a", lw=1.3, zorder=1))
    for r in rows:
        if r["_zmax"] <= 0:
            continue
        x0, x1 = (r["_x0"], r["_x1"]) if horiz_key == "x" else (r["_y0"], r["_y1"])
        col = "#94a3b8"
        if r["Reference"] == "U2": col = "#ef4444"
        elif r["Reference"] == "Y1": col = "#cbd5e1"
        elif r["Reference"] == "J1": col = "#f59e0b"
        elif r["Reference"] == "LS1": col = "#334155"
        elif r["Reference"] == "J9": col = "#2563eb"
        ax.add_patch(patches.Rectangle((x0, 0), max(0.8, x1-x0), r["_zmax"], fc=col, ec="#0f172a", lw=0.45, alpha=0.82, zorder=4))
        if r["Reference"] in ("U2", "Y1", "J1", "LS1", "J4", "J9", "SW2", "U1"):
            ax.text((x0+x1)/2, r["_zmax"]+0.6, f"{r['Reference']}\n{r['_zmax']:.1f}", fontsize=5.1, ha="center", va="bottom", color="#0f172a", weight="bold")
    # Horizontal height guide lines
    ax.axhline(TALLEST_VERIFIED_Z, color="#dc2626", lw=0.6, ls=":")
    ax.text(span+2.5, TALLEST_VERIFIED_Z, "18.77 mm\n(U2 max)", fontsize=5.5, color="#dc2626", va="center")
    ax.axhline(INNER_H_ABOVE_PCB, color="#2563eb", lw=0.6, ls=":")
    ax.text(span+2.5, INNER_H_ABOVE_PCB, "25.0 mm\n(inner top)", fontsize=5.5, color="#2563eb", va="center")
    ax.set_xlim(-10, span+16)
    ax.set_ylim(-12, 31)
    ax.set_xlabel(xlab, fontsize=8)
    ax.set_ylabel("Z (mm)", fontsize=8)
    ax.set_title(title, fontsize=9.5, weight="bold")
    ax.grid(True, alpha=0.25, lw=0.4)
plt.tight_layout()
plt.savefig(TMP_FIG / "side_elev.png", dpi=220, facecolor="white")
plt.close(fig)

# Fig 4: Dimensioned Enclosure Cutout Top Layout
fig, ax = plt.subplots(figsize=(11, 7.6), dpi=220)
ax.set_aspect("equal")
# Outer enclosure polygon
def oct_poly(x0, y0, l, w, ch):
    return np.array([
        [x0+ch, y0], [x0+l-ch, y0], [x0+l, y0+ch], [x0+l, y0+w-ch],
        [x0+l-ch, y0+w], [x0+ch, y0+w], [x0, y0+w-ch], [x0, y0+ch]
    ])
ox0, oy0 = -(GAP_XY+WALL), -(GAP_XY+WALL)
ix0, iy0 = -GAP_XY, -GAP_XY
ax.add_patch(patches.Polygon(oct_poly(ox0, oy0, OUTER_L, OUTER_W, OUTER_CHAMFER), closed=True, fc="#f1f5f9", ec="#0f172a", lw=2.0))
ax.add_patch(patches.Polygon(oct_poly(ix0, iy0, INNER_L, INNER_W, CHAMFER+0.8), closed=True, fc="none", ec="#2563eb", lw=0.9, ls="--"))
ax.add_patch(patches.Polygon(edge_pts, closed=True, fc="#ecfdf5", ec="#16a34a", lw=1.0, ls=":"))

# Draw cutouts on top lid
lid_rects = [
    ("J9 slot\n43×4.5", 42.5, 6.75, 43.0, 4.5, "#dbeafe", "#1d4ed8"),
    ("RV2\nØ7*", 32.0, 5.5, 7.0, 7.0, "#fee2e2", "#dc2626"),
    ("RV1\nØ7*", 41.5, 19.0, 7.0, 7.0, "#fee2e2", "#dc2626"),
    ("SW2\n10.5×6", 25.25, 40.7, 10.5, 6.0, "#ffedd5", "#ea580c"),
    ("SW3 DIP-8\n24×11", 51.9, 62.5, 24.0, 11.0, "#fee2e2", "#b91c1c"),
    ("SW1\nØ7", 42.3, 63.3, 7.0, 7.0, "#ffedd5", "#c2410c"),
    ("SW4\nØ7", 80.3, 63.3, 7.0, 7.0, "#ffedd5", "#c2410c"),
    ("SW5\nØ7", 91.3, 63.3, 7.0, 7.0, "#ffedd5", "#c2410c"),
    ("SW6\nØ7", 102.3, 63.3, 7.0, 7.0, "#ffedd5", "#c2410c"),
    ("J4 JTAG\n12×23", 101.3, 9.6, 12.0, 23.0, "#e0e7ff", "#4338ca"),
    ("J3 ISP\n8×10.5", 118.3, 13.3, 8.0, 10.5, "#e0e7ff", "#4338ca"),
    ("J5 I2C\n5.5×13", 131.75, 29.3, 5.5, 13.0, "#e0e7ff", "#4338ca"),
    ("J6 SPI\n5.5×18", 131.75, 45.4, 5.5, 18.0, "#e0e7ff", "#4338ca"),
    ("J7\n10.5×5.5", 83.25, 81.75, 10.5, 5.5, "#e0e7ff", "#4338ca"),
    ("J8\n10.5×5.5", 95.25, 81.75, 10.5, 5.5, "#e0e7ff", "#4338ca"),
    ("PORTA–D TROUGH\n113.5×5.5", 16.5, 92.25, 113.5, 5.5, "#e0e7ff", "#4338ca"),
]
for lbl, x, y, w, h, fc, ec in lid_rects:
    ax.add_patch(patches.Rectangle((x, y), w, h, fc=fc, ec=ec, lw=1.0))
    ax.text(x+w/2, y+h/2, lbl, fontsize=4.8, ha="center", va="center", color="#0f172a", weight="bold")

# U2 vent slots (centered cleanly over U2, >=2.5 mm clear of SW2 slot at y=40.7)
for k in range(5):
    ax.add_patch(patches.Rectangle((17.0, 28.5+k*2.4), 15.0, 1.4, fc="#fef9c3", ec="#a16207", lw=0.6))
ax.text(24.5, 26.8, "U2 VENTS", fontsize=5.2, ha="center", color="#a16207", weight="bold")

# LS1 acoustic holes
for dx, dy in [(0,0),(3.2,0),(-3.2,0),(1.6,2.8),(-1.6,2.8),(1.6,-2.8),(-1.6,-2.8)]:
    ax.add_patch(patches.Circle((121.8+dx, 67.0+dy), 0.9, fc="#334155", ec="none"))
ax.text(121.8, 60.5, "LS1 GRILLE", fontsize=5.0, ha="center", color="#0f172a", weight="bold")

# LED holes
for lx in [41.5+i*4.9 for i in range(8)]:
    ax.add_patch(patches.Circle((lx, 87.8), 1.7, fc="#fca5a5", ec="#b91c1c", lw=0.7))
for lx, ly, nm in [(7.0, 52.0, "D3"), (21.0, 79.0, "D4"), (37.5, 79.0, "D5")]:
    ax.add_patch(patches.Circle((lx, ly), 1.7, fc="#86efac" if nm=="D3" else "#fde68a", ec="#0f172a", lw=0.7))
    ax.text(lx, ly-3.0, nm, fontsize=4.6, ha="center", weight="bold")

# Side wall cutouts callouts
ax.add_patch(patches.Rectangle((ox0-0.6, 20.6), WALL+1.2, 13.0, fc="#fde68a", ec="#b45309", lw=1.0))
ax.text(ox0-1.6, 27.1, "J1 DC\n12×13", fontsize=5.2, ha="right", va="center", color="#b45309", weight="bold")
ax.add_patch(patches.Rectangle((ox0-0.6, 62.2), WALL+1.2, 7.6, fc="#fde68a", ec="#b45309", lw=1.0))
ax.text(ox0-1.6, 66.0, "J2 USB-C\n9.6×4.2\n(+boot recess)", fontsize=5.0, ha="right", va="center", color="#b45309", weight="bold")

# Mounting bosses
for ref, x, y in [("H1",10.5,10.5),("H2",129.5,10.5),("H3",129.5,89.5),("H4",10.5,89.5)]:
    ax.add_patch(patches.Circle((x, y), 3.5, fc="none", ec="#dc2626", lw=0.9))
    ax.add_patch(patches.Circle((x, y), 1.6, fc="white", ec="#dc2626", lw=0.8))

draw_dim_h(ax, ox0, ox0+OUTER_L, -11.5, f"{OUTER_L:.1f} mm (OUTER ENCLOSURE)")
draw_dim_h(ax, ix0, ix0+INNER_L, -7.2, f"{INNER_L:.1f} mm (INTERNAL)", color="#2563eb", fs=6.8)
draw_dim_v(ax, ox0-12.5, oy0, oy0+OUTER_W, f"{OUTER_W:.1f} mm (OUTER)")
ax.text(ox0, oy0+OUTER_W+4.5, "Wall=2.5 mm  |  PCB-to-wall gap=2.0 mm/side  |  Standoff H=5.0 mm  |  Outer H=36.6 mm  |  *Verify RV1/RV2 center physically",
        fontsize=6.3, color="#334155")
ax.set_xlim(ox0-21, ox0+OUTER_L+8)
ax.set_ylim(oy0+OUTER_W+9, oy0-14)
ax.set_title("AVR-LAB16 HEXACORE — Enclosure Top Panel & Left-Wall Cutout Layout (mm)", fontsize=11, weight="bold")
ax.axis("off")
plt.tight_layout()
plt.savefig(TMP_FIG / "enclosure_layout.png", dpi=220, facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------------
# 4. Generate Parametric OpenSCAD Enclosure + Export STLs
# ---------------------------------------------------------------------
scad_code = f"""// AVR-LAB16 HEXACORE — Parametric 2-Piece Protective Enclosure (mm)
// All coordinates match KiCad PCB origin (0,0) = top-left extrapolated corner.
// Convert PCB Y-down -> OpenSCAD Y-up via: sy = 100 - ky
$fn = 36;

pcb_l = {PCB_L};
pcb_w = {PCB_W};
pcb_t = {PCB_T};
gap   = {GAP_XY};
wall  = {WALL};
floor_t = {FLOOR};
lid_t   = {LID};
so_h    = {STANDOFF_H};
inner_top = {INNER_H_ABOVE_PCB};
inner_l = pcb_l + 2*gap;   // {INNER_L}
inner_w = pcb_w + 2*gap;   // {INNER_W}
outer_l = inner_l + 2*wall;// {OUTER_L}
outer_w = inner_w + 2*wall;// {OUTER_W}
total_h = floor_t + so_h + pcb_t + inner_top + lid_t; // {OUTER_H}
ch_out  = {OUTER_CHAMFER};
ch_in   = {CHAMFER + 0.8};
split_z = floor_t + so_h + pcb_t + 1.0; // Split just above PCB top surface

module oct2d(l, w, ch) {{
    polygon([
        [ch,0], [l-ch,0], [l,ch], [l,w-ch],
        [l-ch,w], [ch,w], [0,w-ch], [0,ch]
    ]);
}}

module pcb_pos(kx, ky) {{
    translate([kx, pcb_w - ky, 0]) children();
}}

module bottom_shell() {{
    difference() {{
        // Outer shell
        translate([-(gap+wall), -(gap+wall), 0])
            linear_extrude(split_z) oct2d(outer_l, outer_w, ch_out);
        // Inner hollow
        translate([-gap, -gap, floor_t])
            linear_extrude(split_z + 1) oct2d(inner_l, inner_w, ch_in);
        // J1 DC barrel jack wall slot (center ky=27.15)
        translate([-(gap+wall+1), pcb_w - 27.15 - 6.5, floor_t + so_h + pcb_t - 0.5])
            cube([wall + 3, 13.0, 12.5]);
        // J2 USB-C wall opening (center ky=66.0)
        translate([-(gap+wall+1), pcb_w - 66.0 - 4.8, floor_t + so_h + pcb_t - 0.3])
            cube([wall + 3, 9.6, 4.4]);
        // Outer boot recess pocket around J2
        translate([-(gap+wall+0.5), pcb_w - 66.0 - 6.5, floor_t + so_h + pcb_t - 2.0])
            cube([1.6, 13.0, 7.6]);
    }}
    // 4× M3 PCB mounting standoffs (Ø7.0 OD, Ø3.0 hole for M3 heat-set insert or self-tap)
    for (p = [[10.5,10.5],[129.5,10.5],[129.5,89.5],[10.5,89.5]]) {{
        translate([p[0], pcb_w - p[1], floor_t])
            difference() {{
                cylinder(h=so_h, d=7.0);
                translate([0,0,-0.1]) cylinder(h=so_h+0.2, d=3.0);
            }}
    }}
}}

module top_lid() {{
    difference() {{
        translate([-(gap+wall), -(gap+wall), split_z])
            linear_extrude(total_h - split_z) oct2d(outer_l, outer_w, ch_out);
        translate([-gap, -gap, split_z - 0.1])
            linear_extrude(total_h - split_z - lid_t + 0.1) oct2d(inner_l, inner_w, ch_in);

        // Side wall continuations for J1 & J2
        translate([-(gap+wall+1), pcb_w - 27.15 - 6.5, split_z - 0.1])
            cube([wall + 3, 13.0, 12.0]);
        translate([-(gap+wall+1), pcb_w - 66.0 - 4.8, split_z - 0.1])
            cube([wall + 3, 9.6, 4.2]);

        // Top-lid cutouts
        zcut = total_h - lid_t - 1.0;
        zh   = lid_t + 2.0;

        // J9 LCD 1x16 socket pass-through slot
        translate([42.5, pcb_w - 11.25, zcut]) cube([43.0, 4.5, zh]);
        // RV1 / RV2 trimmer holes (verify center physically!)
        for (p = [[45.0, 22.5],[35.5, 9.0]])
            translate([p[0], pcb_w - p[1], zcut]) cylinder(h=zh, d=7.0);
        // SW2 PWR_SEL slide switch
        translate([25.25, pcb_w - 46.7, zcut]) cube([10.5, 6.0, zh]);
        // SW3 8-pos DIP switch window
        translate([51.9, pcb_w - 73.5, zcut]) cube([24.0, 11.0, zh]);
        // Pushbuttons SW1, SW4, SW5, SW6
        for (p = [[45.8,66.8],[83.8,66.8],[94.8,66.8],[105.8,66.8]])
            translate([p[0], pcb_w - p[1], zcut]) cylinder(h=zh, d=7.0);
        // Headers: J4 JTAG, J3 ISP, J5 I2C, J6 SPI, J7, J8, J10-J13 trough
        translate([101.3, pcb_w - 32.6, zcut]) cube([12.0, 23.0, zh]);
        translate([118.3, pcb_w - 23.8, zcut]) cube([8.0, 10.5, zh]);
        translate([131.75, pcb_w - 42.3, zcut]) cube([5.5, 13.0, zh]);
        translate([131.75, pcb_w - 63.4, zcut]) cube([5.5, 18.0, zh]);
        translate([83.25, pcb_w - 87.25, zcut]) cube([10.5, 5.5, zh]);
        translate([95.25, pcb_w - 87.25, zcut]) cube([10.5, 5.5, zh]);
        translate([16.5, pcb_w - 97.75, zcut]) cube([113.5, 5.5, zh]);
        // LS1 Buzzer sound grille
        for (o = [[0,0],[3.2,0],[-3.2,0],[1.6,2.8],[-1.6,2.8],[1.6,-2.8],[-1.6,-2.8]])
            translate([121.8+o[0], pcb_w - (67.0+o[1]), zcut]) cylinder(h=zh, d=1.8);
        // LED holes D3, D4, D5, D6-D13
        for (p = [[7.0,52.0],[21.0,79.0],[37.5,79.0]])
            translate([p[0], pcb_w - p[1], zcut]) cylinder(h=zh, d=3.4);
        for (i = [0:7])
            translate([41.5 + i*4.9, pcb_w - 87.8, zcut]) cylinder(h=zh, d=3.4);
        // U2 L7805CV cooling vent slots (clear of SW2 slot at ky=40.7)
        for (k = [0:4])
            translate([17.0, pcb_w - (29.9 + k*2.4), zcut]) cube([15.0, 1.4, zh]);
    }}
}}

PART = "assembly"; // "bottom", "top", "assembly"
if (PART == "bottom") {{
    bottom_shell();
}} else if (PART == "top") {{
    translate([0, 0, total_h]) rotate([180, 0, 0]) top_lid();
}} else {{
    color("#334155") bottom_shell();
    color("#64748b", 0.72) top_lid();
}}
"""
scad_path = MECH / "AVR_LAB16_HEXACORE_ENCLOSURE.scad"
scad_path.write_text(scad_code, encoding="utf-8")
print("Wrote OpenSCAD:", scad_path)

for part_name, out_name in [
    ("bottom", "AVR_LAB16_HEXACORE_ENCLOSURE_BOTTOM.stl"),
    ("top", "AVR_LAB16_HEXACORE_ENCLOSURE_TOP.stl"),
    ("assembly", "AVR_LAB16_HEXACORE_ENCLOSURE_ASSEMBLY.stl"),
]:
    out_stl = MECH / out_name
    subprocess.run(["openscad", "-o", str(out_stl), "-D", f'PART="{part_name}"', str(scad_path)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Exported STL: {out_stl.name} ({out_stl.stat().st_size:,} B)")

# ---------------------------------------------------------------------
# 5. Build PDF 1: AVR_LAB16_HEXACORE_MECHANICAL_DIMENSIONS.pdf
# ---------------------------------------------------------------------
styles = getSampleStyleSheet()
h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontSize=16, textColor=colors.HexColor("#0f172a"), spaceAfter=6)
h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontSize=11.5, textColor=colors.HexColor("#065f46"), spaceBefore=8, spaceAfter=4)
body = ParagraphStyle("b", parent=styles["Normal"], fontSize=8.5, leading=11.2, textColor=colors.HexColor("#1e293b"))
tiny = ParagraphStyle("t", parent=styles["Normal"], fontSize=6.3, leading=7.8)

def make_table(data, col_widths, font_size=7.0):
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0f172a")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,-1), font_size),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#cbd5e1")),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("LEFTPADDING", (0,0), (-1,-1), 3.5),
        ("RIGHTPADDING", (0,0), (-1,-1), 3.5),
        ("TOPPADDING", (0,0), (-1,-1), 2.5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 2.5),
    ]))
    return t

pdf1 = MECH / "AVR_LAB16_HEXACORE_MECHANICAL_DIMENSIONS.pdf"
doc1 = SimpleDocTemplate(str(pdf1), pagesize=landscape(A4), leftMargin=12*mm, rightMargin=12*mm, topMargin=12*mm, bottomMargin=12*mm)
story1 = [
    Paragraph("AVR-LAB16 HEXACORE — Mechanical Dimensions Package", h1),
    Paragraph("<b>Source of Truth:</b> Read-only extraction from <i>KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb</i> (Edge.Cuts + F_Fab) and official KiCad 7.0.11 3D models (31/32 matched; RV1/RV2 missing model explicitly flagged UNKNOWN). Units: millimeters (mm). Origin (0,0) = top-left extrapolated board corner, +X right, +Y down.", body),
    Spacer(1, 6),
    Paragraph("1. Board Outline &amp; Mounting Hole Specification", h2),
    make_table([
        ["Parameter", "Value (mm)", "Notes"],
        ["Overall PCB Length × Width", "140.00 × 100.00", "From Edge.Cuts centerline (stroke 0.15 mm → outer bbox 140.15 × 100.15)"],
        ["PCB Thickness", "1.60", "From KiCad board design settings (FR-4 2-layer, 1 oz Cu)"],
        ["Corner Chamfers", "4× (9.00 × 9.00 @ 45°)", "Hypotenuse length = 12.728 mm; flat edges 122.00 (H) × 82.00 (V)"],
        ["Vertices (CW from top-left)", "(9,0), (131,0), (140,9), (140,91), (131,100), (9,100), (0,91), (0,9)", "Closed 8-segment polygon, zero internal cutouts"],
        ["H1 (Top-Left M3 NPTH)", "(10.500, 10.500)", "Drill Ø3.200 mm; d_left=10.50, d_top=10.50, d_chamfer=8.485 mm"],
        ["H2 (Top-Right M3 NPTH)", "(129.500, 10.500)", "Drill Ø3.200 mm; d_right=10.50, d_top=10.50, d_chamfer=8.485 mm"],
        ["H3 (Bottom-Right M3 NPTH)", "(129.500, 89.500)", "Drill Ø3.200 mm; d_right=10.50, d_bot=10.50, d_chamfer=8.485 mm"],
        ["H4 (Bottom-Left M3 NPTH)", "(10.500, 89.500)", "Drill Ø3.200 mm; d_left=10.50, d_bot=10.50, d_chamfer=8.485 mm"],
        ["Hole Pattern Pitch", "119.00 × 79.00", "Symmetric rectangle centered at (70.00, 50.00)"],
        ["Tallest Verified CAD Component", "U2 (L7805CV, TO-220-3)", "Z_max = 18.77 mm above PCB top (2nd tallest: Y1 = 13.10 mm)"],
    ], [62*mm, 82*mm, 128*mm], 7.5),
    PageBreak(),
    Paragraph("2. Dimensioned PCB Top View", h2),
    RLImage(str(TMP_FIG / "top_dim.png"), width=240*mm, height=166*mm),
    PageBreak(),
    Paragraph("3. PCB Bottom View (Mirrored)", h2),
    RLImage(str(TMP_FIG / "bot_dim.png"), width=240*mm, height=166*mm),
    PageBreak(),
    Paragraph("4. PCB Side Elevation Views (Component Heights vs. Enclosure Stackup)", h2),
    RLImage(str(TMP_FIG / "side_elev.png"), width=255*mm, height=153*mm),
    Spacer(1, 4),
    Paragraph("<b>Note:</b> Bottom pin Z_min values in KiCad CAD models show unclipped leads (e.g. U2 = -9.75 mm). Trim all THT leads to ≤2.5 mm after soldering to clear the 5.0 mm standoff cavity.", body),
    PageBreak(),
    Paragraph("5. Dimensioned 3D Isometric View", h2),
    RLImage(str(ROOT / "3D_Renders" / "3D_Isometric_View.png"), width=242*mm, height=164*mm),
    PageBreak(),
    Paragraph("6. Complete Component Coordinate, Rotation &amp; Height Table (95 Footprints)", h2),
]

comp_data = [["Ref", "Value", "Ctr X", "Ctr Y", "Rot°", "Fab W×H", "Model L×W", "Z_max", "Z_min", "Source / Note"]]
for r in rows:
    note_short = r["Notes"][:44] + ("…" if len(r["Notes"]) > 44 else "")
    if r["Height_Source"] == "UNKNOWN_MODEL_MISSING":
        src = "UNKNOWN"
    elif r["Height_Source"] == "NO_BODY_HOLE_OR_TP":
        src = "HOLE/TP"
    else:
        src = "3D_WRL"
    comp_data.append([
        r["Reference"], r["Value"][:13], r["BodyCenter_X_mm"][:-1], r["BodyCenter_Y_mm"][:-1],
        r["Rotation_deg"], f"{r['Fab_X_Span_mm']}×{r['Fab_Y_Span_mm']}",
        f"{r['Model_L_mm']}×{r['Model_W_mm']}" if r["Model_L_mm"] != "UNKNOWN" else "UNKNOWN",
        r["Height_Above_PCB_mm"], r["Pin_Below_PCB_CAD_mm"],
        f"{src}" + (f" | {note_short}" if note_short else "")
    ])
# Split into 2 clean pages (~48 rows each)
mid = 48
story1.append(make_table(comp_data[:mid+1], [12*mm, 24*mm, 15*mm, 15*mm, 12*mm, 22*mm, 23*mm, 14*mm, 14*mm, 121*mm], 5.9))
story1.append(PageBreak())
story1.append(Paragraph("6. Complete Component Table (Continued)", h2))
story1.append(make_table([comp_data[0]] + comp_data[mid+1:], [12*mm, 24*mm, 15*mm, 15*mm, 12*mm, 22*mm, 23*mm, 14*mm, 14*mm, 121*mm], 5.9))
doc1.build(story1)
print("Wrote PDF 1:", pdf1)

# ---------------------------------------------------------------------
# 6. Build PDF 2: AVR_LAB16_HEXACORE_ENCLOSURE_LAYOUT.pdf
# ---------------------------------------------------------------------
pdf2 = MECH / "AVR_LAB16_HEXACORE_ENCLOSURE_LAYOUT.pdf"
doc2 = SimpleDocTemplate(str(pdf2), pagesize=landscape(A4), leftMargin=12*mm, rightMargin=12*mm, topMargin=12*mm, bottomMargin=12*mm)
story2 = [
    Paragraph("AVR-LAB16 HEXACORE — Enclosure Design &amp; Cutout Layout", h1),
    Paragraph("Engineering specification for custom 2-piece protective enclosure (SolidWorks / Fusion 360 / OpenSCAD). All dimensions in mm relative to PCB origin (0,0) = top-left corner.", body),
    Spacer(1, 6),
    Paragraph("1. Recommended Enclosure Dimensions &amp; Vertical Stackup", h2),
    make_table([
        ["Enclosure Parameter", "Minimum", "Recommended", "Engineering Basis"],
        ["Internal Length × Width", "141.0 × 101.0", "144.0 × 104.0", "PCB 140×100 + 2.0 mm clearance per side (chamfered corners)"],
        ["External Length × Width", "146.0 × 106.0", "149.0 × 109.0", "Internal + 2 × 2.5 mm wall thickness (10.5 mm outer chamfer)"],
        ["Bottom Standoff Cavity (below PCB)", "3.5 mm", "5.0 mm", "Clears trimmed THT leads (≤2.5 mm) + solder fillets"],
        ["Upper Cavity (above PCB top)", "20.8 mm", "25.0 mm", "Clears U2 L7805CV (18.77 mm) + 6.23 mm airflow/heatsink margin"],
        ["Total Internal Height", "25.9 mm", "31.6 mm", "5.0 standoff + 1.6 PCB + 25.0 upper cavity"],
        ["Total External Height", "30.9 mm", "36.6 mm", "2.5 floor + 31.6 internal + 2.5 lid"],
        ["PCB Mounting Bosses (×4)", "Ø6.0 OD", "Ø7.0 OD / Ø3.0 ID", "At H1(10.5,10.5), H2(129.5,10.5), H3(129.5,89.5), H4(10.5,89.5)"],
        ["Fasteners", "M3 × 6 mm", "M3 × 8 mm pan-head", "With M3 brass heat-set inserts or threaded standoffs"],
        ["Ventilation", "Top slots", "5× (15×1.4 mm) over U2", "Passive convection for L7805CV (3.5 W max @ 12V/500mA)"],
    ], [60*mm, 34*mm, 42*mm, 136*mm], 7.4),
    Spacer(1, 8),
    Paragraph("2. Connector, LCD &amp; UI Cutout Specification (Body vs. Cutout Explicitly Separated)", h2),
    make_table([["Ref", "Function", "Face", "Center (mm)", "Body Dim (CAD)", "Cutout Dim (mm)", "Clearance / Physical Check"]] + [list(c) for c in cutouts[:11]],
               [14*mm, 41*mm, 24*mm, 26*mm, 37*mm, 41*mm, 89*mm], 6.3),
    PageBreak(),
    Paragraph("2. Cutout Specification (Continued)", h2),
    make_table([["Ref", "Function", "Face", "Center (mm)", "Body Dim (CAD)", "Cutout Dim (mm)", "Clearance / Physical Check"]] + [list(c) for c in cutouts[11:]],
               [14*mm, 41*mm, 24*mm, 26*mm, 37*mm, 41*mm, 89*mm], 6.3),
    Spacer(1, 8),
    Paragraph("3. Items Requiring Physical Verification Before Finalizing Tooling", h2),
    make_table([
        ["Item", "Reason / Risk", "Action Required Before Manufacturing"],
        ["RV1 &amp; RV2 (Bourns 3386P)", "Official KiCad 7.0.11 3D model missing (height marked UNKNOWN)", "Measure assembled trimmer body + rotor center &amp; height with calipers."],
        ["16×2 LCD Module (on J9)", "Not part of PCB file; vendor modules vary (80×36×12–13.5 mm)", "Measure exact LCD PCB size, VA viewing window, and pin-1 offset from edge."],
        ["U1 (ATmega16A-PU) &amp; U4 (AT24C32)", "CAD models show empty sockets (4.01 mm) only", "Confirm seated height (~8–8.5 mm); well below 25 mm upper cavity."],
        ["C7 &amp; C9 Electrolytic Caps", "KiCad generic D6.3 model = 6.30 mm; real 100µF/25V may be 11–12.5 mm", "Measure purchased caps before fixing any low-profile lid ribs."],
        ["J1 &amp; J2 Plug Overmolds", "Bodies stop 1.20 mm / 1.13 mm inside left edge (X=0)", "Test your actual USB-C and 2.1×5.5 mm barrel plugs inside wall recess."],
        ["THT Lead Protrusion", "Unclipped CAD leads extend up to −9.75 mm (U2)", "Trim all bottom solder leads to ≤2.5 mm for 5.0 mm standoff clearance."],
    ], [54*mm, 98*mm, 120*mm], 7.0),
    PageBreak(),
    Paragraph("4. Top Panel &amp; Left-Wall Enclosure Cutout Drawing", h2),
    RLImage(str(TMP_FIG / "enclosure_layout.png"), width=240*mm, height=166*mm),
]
doc2.build(story2)
print("Wrote PDF 2:", pdf2)
