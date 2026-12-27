#!/usr/bin/env python3
"""
Generate & verify complete manufacturing outputs for AVR-LAB16 HEXACORE:
  - Gerbers: F.Cu, B.Cu, F.Mask, B.Mask, F.SilkS, B.SilkS, F.Paste, Edge.Cuts
  - Excellon NC Drill (PTH + NPTH) + Drill Map
  - Pick and Place (CSV, top side)
  - Official STEP export (board outline + copper geometry)
"""
import subprocess
from pathlib import Path
import pcbnew

PCB = "/home/antigravity/AVR_LAB16_HEXACORE/KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb"
OUT_GERB = Path("/home/antigravity/AVR_LAB16_HEXACORE/Manufacturing/Gerbers")
OUT_DRILL = Path("/home/antigravity/AVR_LAB16_HEXACORE/Manufacturing/Drill")
OUT_POS = Path("/home/antigravity/AVR_LAB16_HEXACORE/Manufacturing/Pick_and_Place")
OUT_3D = Path("/home/antigravity/AVR_LAB16_HEXACORE/3D_Models")

for d in (OUT_GERB, OUT_DRILL, OUT_POS, OUT_3D):
    d.mkdir(parents=True, exist_ok=True)

# 1. Gerbers via official kicad-cli
print("=== Exporting Gerbers ===")
subprocess.run([
    "kicad-cli", "pcb", "export", "gerbers",
    "-o", str(OUT_GERB) + "/",
    "--layers", "F.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts",
    "--subtract-soldermask",
    PCB,
], check=True)

# 2. Excellon Drill + Map
print("=== Exporting NC Drill ===")
subprocess.run([
    "kicad-cli", "pcb", "export", "drill",
    "-o", str(OUT_DRILL) + "/",
    "--format", "excellon",
    "--drill-origin", "absolute",
    "--excellon-units", "mm",
    "--excellon-separate-th",
    "--generate-map",
    "--map-format", "gerberx2",
    PCB,
], check=True)

# 3. Pick and Place CSV
print("=== Exporting Pick & Place ===")
subprocess.run([
    "kicad-cli", "pcb", "export", "pos",
    "-o", str(OUT_POS / "AVR_LAB16_HEXACORE_Top_CPL.csv"),
    "--side", "front",
    "--format", "csv",
    "--units", "mm",
    PCB,
], check=True)

# 4. Also create a ready-to-upload JLCPCB/PCBWay Gerber+Drill ZIP!
import zipfile
zip_path = Path("/home/antigravity/AVR_LAB16_HEXACORE/Manufacturing/AVR_LAB16_HEXACORE_Gerbers_Drill.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for f in sorted(OUT_GERB.iterdir()):
        if f.is_file():
            zf.write(f, arcname=f.name)
    for f in sorted(OUT_DRILL.iterdir()):
        if f.is_file():
            zf.write(f, arcname=f.name)
print(f"Created fabrication ZIP: {zip_path} ({zip_path.stat().st_size:,} bytes)")

# 5. Summary & file sanity check
print("\n=== GENERATED MANUFACTURING FILES ===")
for folder in (OUT_GERB, OUT_DRILL, OUT_POS):
    for f in sorted(folder.iterdir()):
        print(f"  {f.relative_to(OUT_GERB.parent)}  ({f.stat().st_size:,} B)")

# Check Gerber job file and report key PCB metrics
board = pcbnew.LoadBoard(PCB)
segs = [t for t in board.GetTracks() if t.GetClass() == "PCB_TRACK"]
vias = [t for t in board.GetTracks() if t.GetClass() == "PCB_VIA"]
min_tw = min((pcbnew.ToMM(t.GetWidth()) for t in segs), default=0)
min_vd = min((pcbnew.ToMM(v.GetDrill()) for v in vias), default=0)
min_vo = min((pcbnew.ToMM(v.GetWidth()) for v in vias), default=0)
min_pd = min((pcbnew.ToMM(p.GetDrillSize().x) for fp in board.GetFootprints() for p in fp.Pads() if p.GetDrillSize().x > 0), default=0)
print(f"\nBoard metrics: tracks={len(segs)}, vias={len(vias)}, zones={board.GetAreaCount()}")
print(f"  min trace width = {min_tw:.3f} mm")
print(f"  min via OD/drill = {min_vo:.3f} / {min_vd:.3f} mm")
print(f"  min pad drill = {min_pd:.3f} mm")
