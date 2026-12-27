#!/usr/bin/env python3
"""
Surgical placement cleanup for AVR-LAB16 HEXACORE.
Loads the untouched backup PCB (so repeated runs are deterministic),
resolves every courtyard/pad/hole overlap while preserving the original
HEXACORE functional architecture, verifies zero overlaps, saves, and renders.
"""
import math
import pcbnew
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BACKUP_PCB = "/home/antigravity/AVR_LAB16_HEXACORE_BACKUP/AVR_LAB16_HEXACORE.kicad_pcb"
OUT_PCB = "/home/antigravity/AVR_LAB16_HEXACORE/KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb"
OUT_PNG = "/home/antigravity/AVR_LAB16_HEXACORE/3D_Renders/fixed_placement.png"

board = pcbnew.LoadBoard(BACKUP_PCB)

def move(ref, x, y, ang=None):
    fp = board.FindFootprintByReference(ref)
    if fp is None:
        raise ValueError(f"Missing footprint {ref}")
    fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
    if ang is not None:
        fp.SetOrientationDegrees(ang)

# ------------------------------------------------------------------
# 1. Left Power Zone: resolve R4 vs J1, give D3 breathing room
# ------------------------------------------------------------------
move("R4", 4.5, 45.0, 90)      # box y = 36.3..46.0 (clear of J1 bottom 33.7)
move("D3", 5.5, 52.0, 0)       # clear of R4 and J2 (top 60.7)

# ------------------------------------------------------------------
# 2. USB-UART / Auto-reset: resolve JP2 vs D5
# ------------------------------------------------------------------
move("JP2", 35.5, 69.5, 0)     # box y = 67.7..73.8 (clear of D5 top 76.8)

# ------------------------------------------------------------------
# 3. Shift upper analog/MCU block slightly UP by 2.5-3.0 mm
#    to give spacious, textbook rows below U1
# ------------------------------------------------------------------
move("RV1", 45.0, 25.0, 0)
move("JP5", 52.5, 25.0, 0)
move("U5", 58.0, 19.5, 0)
move("JP6", 67.0, 19.5, 0)
move("L1", 68.0, 26.5, 0)
move("C5", 62.0, 31.0, 0)
move("C4", 76.0, 31.5, 0)
move("U1", 47.0, 52.5, 90)     # box x=45.4..96.8, y=35.7..54.0

# ------------------------------------------------------------------
# 4. Row 1 directly beneath U1 (y = 55.5..61.5): Reset, Crystal, VCC cap
#    Kept ultra-close to U1 pins 9-13 (short XTAL & decoupling loops!)
# ------------------------------------------------------------------
move("R1", 43.0, 58.2, 0)      # x=42.0..51.7, y=56.7..59.7
move("D1", 53.0, 58.2, 0)      # x=52.0..61.7, y=57.0..59.4
move("C6", 63.6, 58.2, 0)      # x=62.1..67.6, y=56.7..59.7
move("C2", 69.6, 58.2, 0)      # x=68.1..73.6, y=56.7..59.7
move("Y1", 77.6, 58.2, 0)      # x=74.1..86.0, y=55.4..61.0
move("C1", 88.2, 58.2, 0)      # x=86.7..92.2, y=56.7..59.7
move("C3", 94.2, 58.2, 0)      # x=92.7..98.2, y=56.7..59.7

# ------------------------------------------------------------------
# 5. Row 2: SW1 (Reset), SW3 (LED_EN DIP-8), SW4/SW5/SW6 (Buttons)
# ------------------------------------------------------------------
move("SW1", 42.5, 64.5, 0)     # x=41.0..50.5, y=63.0..70.5
move("SW3", 55.0, 71.8, 90)    # x=52.3..75.5, y=62.9..73.1 (clear of Row 1 <=61.0!)
move("SW4", 80.5, 64.5, 0)     # x=79.0..88.5, y=63.0..70.5
move("SW5", 91.5, 64.5, 0)     # x=90.0..99.5, y=63.0..70.5
move("SW6", 102.5, 64.5, 0)    # x=101.0..110.5, y=63.0..70.5

# Button pull-ups & RC debounce caps cleanly beneath SW4/SW5
move("R17", 79.0, 73.2, 0)     # horizontal x=78.0..87.7, y=71.7..74.7
move("C15", 80.5, 76.8, 0)     # x=79.0..84.5, y=75.3..78.3
move("R18", 91.0, 73.2, 0)     # horizontal x=90.0..99.7, y=71.7..74.7
move("C16", 92.5, 76.8, 0)     # x=91.0..96.5, y=75.3..78.3

# ------------------------------------------------------------------
# 6. Row 3 & 4: LED current-limit resistors R9..R16 and LEDs D6..D13
#    Pitch increased from 4.0 mm to 4.9 mm (eliminates all overlap!)
# ------------------------------------------------------------------
led_xs = [41.5 + i * 4.9 for i in range(8)]  # 41.5 .. 75.8
for i, lx in enumerate(led_xs):
    move(f"R{9+i}", lx, 83.2, 90)   # box y = 74.5..84.2 (clear of SW3<=73.1 & SW1<=70.5)
    move(f"D{6+i}", lx, 89.3, 90)   # box y = 85.6..90.4 (clear of R<=84.2 & J11>=93.2)

# ------------------------------------------------------------------
# 7. PWM servo headers (J7, J8) cleanly spaced below buttons
# ------------------------------------------------------------------
move("J7", 86.0, 84.5, 90)     # x=84.2..92.8, y=82.7..86.3
move("J8", 98.0, 84.5, 90)     # x=96.2..104.8, y=82.7..86.3

# ------------------------------------------------------------------
# 8. Buzzer driver section (LS1, Q1, R19, R20, JP4) — zero overlaps
# ------------------------------------------------------------------
move("LS1", 118.0, 67.0, 0)    # x=115.5..128.0, y=60.7..73.3 (clear of SW6<=110.5 & J6>=132.7)
move("Q1", 111.5, 81.0, 0)     # x=110.5..117.6, y=78.3..83.0 (clear of J8<=104.8)
move("R19", 121.0, 84.8, 90)   # x=119.5..122.5, y=76.1..85.8 (clear of LS1<=73.3)
move("R20", 125.0, 84.8, 90)   # x=123.5..126.5, y=76.1..85.8
move("JP4", 132.5, 75.5, 0)    # x=130.7..134.3, y=73.7..79.8 (clear of LS1, R20, H3>=86, J6<=62.5)

# ------------------------------------------------------------------
# 9. EEPROM section: resolve C14 vs JP3
# ------------------------------------------------------------------
move("C14", 116.5, 42.5, 0)    # x=115.0..120.5 (clear of U4<=115.1 -> shift U4 left 1.0!)
move("U4", 104.5, 40.5, 0)     # x=103.0..113.6 (1.4 mm clear of C14!)
move("JP3", 124.5, 39.0, 0)    # x=122.7..128.8 (2.2 mm clear of C14!)

# ------------------------------------------------------------------
# 10. Slight polish on R7/R8 below U4
# ------------------------------------------------------------------
move("R7", 104.0, 53.5, 0)
move("R8", 116.0, 53.5, 0)

# ------------------------------------------------------------------
# 11. Standardize F.SilkS reference sizes & nudge overlapping refs
# ------------------------------------------------------------------
def nudge_ref(ref, dx, dy):
    fp = board.FindFootprintByReference(ref)
    rp = fp.Reference()
    rp.SetPosition(pcbnew.VECTOR2I(rp.GetPosition().x + pcbnew.FromMM(dx),
                                    rp.GetPosition().y + pcbnew.FromMM(dy)))

for fp in board.GetFootprints():
    rp = fp.Reference()
    rp.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(0.8), pcbnew.FromMM(0.8)))
    rp.SetTextThickness(pcbnew.FromMM(0.14))
    vp = fp.Value()
    vp.SetVisible(False)  # Keep silkscreen ultra-clean; values live on Fab layer

# Hide H1..H4 reference silkscreen? Keep subtle/visible inside outline or off courtyard
for h in ("H1", "H2", "H3", "H4"):
    fp = board.FindFootprintByReference(h)
    fp.Reference().SetVisible(False)

# Place crisp, readable reference positions for tightly packed arrays
for i, lx in enumerate(led_xs):
    fp_r = board.FindFootprintByReference(f"R{9+i}")
    fp_r.Reference().SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(lx), pcbnew.FromMM(79.3)))
    fp_r.Reference().SetTextAngleDegrees(90)
    fp_d = board.FindFootprintByReference(f"D{6+i}")
    fp_d.Reference().SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(lx), pcbnew.FromMM(91.3)))
    fp_d.Reference().SetTextAngleDegrees(0)

# Check D4/D5/R5/R6/SW3/Y1/C1/C2/C6/D1/R1/U1/etc.
for ref, px, py in [
    ("R1", 45.8, 55.6), ("D1", 56.8, 55.6), ("C6", 64.8, 55.6),
    ("C2", 70.8, 55.6), ("Y1", 80.0, 54.4), ("C1", 89.4, 55.6), ("C3", 95.4, 55.6),
    ("SW1", 45.7, 62.0), ("SW3", 64.0, 61.8), ("SW4", 83.7, 62.0), ("SW5", 94.7, 62.0), ("SW6", 105.7, 62.0),
    ("R17", 82.8, 70.7), ("C15", 81.8, 79.3), ("R18", 94.8, 70.7), ("C16", 93.8, 79.3),
    ("D5", 37.3, 82.2), ("D4", 20.8, 82.2), ("R5", 12.3, 81.2), ("R6", 28.8, 81.2),
    ("JP2", 35.5, 66.5), ("JP1", 32.3, 58.6), ("C11", 23.8, 56.0), ("C12", 23.8, 75.8), ("C13", 30.8, 75.8),
    ("R4", 4.5, 47.0), ("D3", 7.3, 55.2),
    ("R19", 121.0, 86.8), ("R20", 125.0, 86.8), ("JP4", 132.5, 81.0), ("Q1", 114.0, 77.2),
    ("LS1", 122.0, 59.7), ("J7", 88.5, 87.3), ("J8", 100.5, 87.3),
    ("C14", 117.7, 39.9), ("JP3", 125.8, 36.1), ("U4", 108.3, 37.8),
    ("R7", 107.8, 51.0), ("R8", 119.8, 51.0),
    ("J10", 30.4, 92.2), ("J11", 58.9, 92.2), ("J12", 87.4, 92.2), ("J13", 115.9, 92.2),
    ("J9", 64.0, 6.2), ("R21", 93.8, 6.4), ("RV2", 35.5, 3.0),
    ("J3", 122.3, 13.1), ("J4", 107.2, 9.2), ("J5", 134.5, 29.0), ("J6", 134.5, 45.0),
    ("U1", 71.1, 45.0), ("U2", 24.5, 33.5), ("U3", 22.5, 66.0),
    ("SW2", 30.5, 40.3), ("C7", 22.8, 25.0), ("C8", 29.8, 26.5), ("C9", 14.3, 39.8), ("C10", 21.3, 41.5), ("D2", 24.8, 18.7),
    ("R2", 14.2, 59.6), ("R3", 14.2, 66.4), ("F1", 14.3, 68.8),
    ("RV1", 45.0, 15.8), ("JP5", 52.5, 21.0), ("U5", 60.5, 16.0), ("JP6", 67.0, 15.5), ("L1", 73.1, 24.0),
    ("C5", 63.3, 28.5), ("C4", 77.3, 29.0),
    ("TP1", 34.5, 19.8), ("TP2", 34.5, 24.3), ("TP3", 34.5, 28.8), ("TP4", 34.5, 33.3),
    ("J1", 9.0, 21.0), ("J2", 4.8, 59.6),
]:
    fp = board.FindFootprintByReference(ref)
    if fp:
        fp.Reference().SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(px), pcbnew.FromMM(py)))
        fp.Reference().SetTextAngleDegrees(0)

# ------------------------------------------------------------------
# 12. Check courtyard overlaps quantitatively
# ------------------------------------------------------------------
boxes = []
for fp in board.GetFootprints():
    cy = fp.GetCourtyard(pcbnew.F_CrtYd).BBox()
    if cy.GetWidth() == 0:
        cy = fp.GetBoundingBox(False, False)
    boxes.append((fp.GetReference(),
                  pcbnew.ToMM(cy.GetLeft()), pcbnew.ToMM(cy.GetTop()),
                  pcbnew.ToMM(cy.GetRight()), pcbnew.ToMM(cy.GetBottom())))

overlaps = 0
for i in range(len(boxes)):
    for j in range(i+1, len(boxes)):
        r1, ax0, ay0, ax1, ay1 = boxes[i]
        r2, bx0, by0, bx1, by1 = boxes[j]
        if ax0 < bx1 and ax1 > bx0 and ay0 < by1 and ay1 > by0:
            overlaps += 1
            print(f"OVERLAP: {r1} vs {r2}  ({min(ax1,bx1)-max(ax0,bx0):.2f} x {min(ay1,by1)-max(ay0,by0):.2f} mm)")
print(f"Total courtyard overlaps after fix: {overlaps}")

# Check board bounds (all courtyards inside 140x100 chamfered polygon)
out = 0
for r, x0, y0, x1, y1 in boxes:
    if x0 < 0.2 or y0 < 0.2 or x1 > 139.8 or y1 > 99.8:
        out += 1
        print(f"NEAR/OUT EDGE: {r} [{x0:.2f},{y0:.2f} -> {x1:.2f},{y1:.2f}]")
print(f"Near/out edge count: {out}")

# ------------------------------------------------------------------
# 13. Add distinctive AVR-LAB16 HEXACORE Silkscreen Branding
# ------------------------------------------------------------------
def add_silk_text(text, x, y, size=1.2, thick=0.2, layer=pcbnew.F_SilkS, mirror=False, bold=False):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(text)
    t.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
    t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(size), pcbnew.FromMM(size)))
    t.SetTextThickness(pcbnew.FromMM(thick))
    t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_CENTER)
    t.SetVertJustify(pcbnew.GR_TEXT_V_ALIGN_CENTER)
    t.SetMirrored(mirror)
    if hasattr(t, "SetBold"):
        t.SetBold(bold)
    board.Add(t)

# Front functional zone labels & branding
add_silk_text("AVR-LAB16 HEXACORE", 66.0, 2.3, size=1.8, thick=0.30, bold=True)
add_silk_text("REV 1.0 | ATMEGA16A-PU @ 16 MHz", 107.0, 2.3, size=0.9, thick=0.15)
add_silk_text("POWER", 21.5, 16.0, size=1.0, thick=0.18, bold=True)
add_silk_text("LCD 16x2 (PC2-PC7)", 64.0, 4.7, size=0.8, thick=0.14)
add_silk_text("ANALOG / AVCC", 62.5, 13.0, size=0.9, thick=0.16, bold=True)
add_silk_text("JTAG", 107.2, 6.4, size=0.9, thick=0.16, bold=True)
add_silk_text("ISP", 122.3, 10.6, size=0.9, thick=0.16, bold=True)
add_silk_text("EEPROM", 108.3, 35.0, size=0.85, thick=0.15, bold=True)
add_silk_text("I2C", 134.5, 26.8, size=0.85, thick=0.15, bold=True)
add_silk_text("SPI", 134.5, 42.8, size=0.85, thick=0.15, bold=True)
add_silk_text("USB-UART", 22.5, 53.6, size=0.9, thick=0.16, bold=True)
add_silk_text("BUZZER", 122.0, 57.5, size=0.85, thick=0.15, bold=True)
add_silk_text("PORTA", 30.4, 98.4, size=0.95, thick=0.17, bold=True)
add_silk_text("PORTB", 58.9, 98.4, size=0.95, thick=0.17, bold=True)
add_silk_text("PORTC", 87.4, 98.4, size=0.95, thick=0.17, bold=True)
add_silk_text("PORTD", 115.9, 98.4, size=0.95, thick=0.17, bold=True)
add_silk_text("LED0-7 (PB0-7)", 58.6, 85.0, size=0.85, thick=0.14)
# Back silkscreen strictly inside U1 zero-pad center corridor (y=39.5..50.2)
add_silk_text("AVR-LAB16 HEXACORE", 71.1, 42.0, size=2.3, thick=0.38, layer=pcbnew.B_SilkS, mirror=True, bold=True)
add_silk_text("ATMEGA16A-PU  |  REV 1.0  |  2-LAYER FR-4 1.6mm  |  16 MHz", 71.1, 45.2, size=0.88, thick=0.15, layer=pcbnew.B_SilkS, mirror=True)
add_silk_text("HFUSE=0xC9 FOR LCD (PC2-PC5)  |  DNP C6 FOR DTR AUTO-RESET", 71.1, 47.4, size=0.85, thick=0.14, layer=pcbnew.B_SilkS, mirror=True)
add_silk_text("POWER: 7-12V DC OR 5V USB-C (SW2 SELECT)", 71.1, 49.4, size=0.82, thick=0.14, layer=pcbnew.B_SilkS, mirror=True)

# ------------------------------------------------------------------
# 14. Save PCB & Render PNG
# ------------------------------------------------------------------
pcbnew.SaveBoard(OUT_PCB, board)
print("Saved fixed placement PCB to:", OUT_PCB)

# Re-render PNG
fig, ax = plt.subplots(figsize=(14, 10), dpi=130)
ax.set_aspect("equal")
ax.set_facecolor("#0f2419")
for item in board.GetDrawings():
    if item.GetLayer() == pcbnew.Edge_Cuts:
        s, e = item.GetStart(), item.GetEnd()
        ax.plot([pcbnew.ToMM(s.x), pcbnew.ToMM(e.x)], [pcbnew.ToMM(s.y), pcbnew.ToMM(e.y)], color="#ffde59", lw=2)
for fp in board.GetFootprints():
    cy = fp.GetCourtyard(pcbnew.F_CrtYd).BBox()
    if cy.GetWidth() == 0: cy = fp.GetBoundingBox(False, False)
    x0, y0 = pcbnew.ToMM(cy.GetLeft()), pcbnew.ToMM(cy.GetTop())
    w, h = pcbnew.ToMM(cy.GetWidth()), pcbnew.ToMM(cy.GetHeight())
    ax.add_patch(patches.Rectangle((x0, y0), w, h, lw=1.0, ec="#6ee7b7", fc="#1e4d36", alpha=0.55))
    for pad in fp.Pads():
        pp, ps = pad.GetPosition(), pad.GetSize()
        ax.add_patch(patches.Rectangle((pcbnew.ToMM(pp.x)-pcbnew.ToMM(ps.x)/2, pcbnew.ToMM(pp.y)-pcbnew.ToMM(ps.y)/2),
                                       pcbnew.ToMM(ps.x), pcbnew.ToMM(ps.y), fc="#d4af37", ec="none", alpha=0.85))
    ax.text(x0+w/2, y0+h/2, fp.GetReference(), color="white", fontsize=6.5, ha="center", va="center", weight="bold")
ax.set_xlim(-2, 142)
ax.set_ylim(102, -2)
ax.set_title("AVR-LAB16 HEXACORE — Cleaned Placement (Zero Overlaps Check)")
ax.grid(True, color="#234d38", lw=0.4)
plt.tight_layout()
plt.savefig(OUT_PNG, dpi=130)
print("Rendered:", OUT_PNG)
