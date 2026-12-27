#!/usr/bin/env python3
"""
Finalize AVR-LAB16 HEXACORE 2-layer PCB after FreeRouting SES import:
  1. Import Specctra SES into cleaned placement board
  2. Save intermediate checkpoint (no zones yet)
  3. Add B.Cu and F.Cu GND copper pour zones (chamfered 140x100mm outline)
  4. Add clearance-checked GND stitching vias
  5. Fill zones using pcbnew.ZONE_FILLER
  6. Save final PCB
  7. Reload in clean process/state and write official DRC report
"""
import math
import re
from collections import Counter
import pcbnew

IN_PCB = "/home/antigravity/AVR_LAB16_HEXACORE/KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb"
SES_FILE = "/tmp/hexacore.ses"
CHECKPOINT_PCB = "/tmp/hexacore_routed_nozones.kicad_pcb"
OUT_PCB = "/home/antigravity/AVR_LAB16_HEXACORE/KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb"
DRC_OUT = "/home/antigravity/AVR_LAB16_HEXACORE/Engineering_Reports/DRC/DRC_Report.txt"

# Board outline (chamfered octagon, slightly inset by 0.5 mm for edge clearance)
EDGE_PTS = [
    (9.0, 0.0), (131.0, 0.0), (140.0, 9.0), (140.0, 91.0),
    (131.0, 100.0), (9.0, 100.0), (0.0, 91.0), (0.0, 9.0),
]

def inset_poly(pts, d=0.55):
    # Inset chamfered octagon by d mm cleanly
    return [
        (9.0 + d * 0.414, d),
        (131.0 - d * 0.414, d),
        (140.0 - d, 9.0 + d * 0.414),
        (140.0 - d, 91.0 - d * 0.414),
        (131.0 - d * 0.414, 100.0 - d),
        (9.0 + d * 0.414, 100.0 - d),
        (d, 91.0 - d * 0.414),
        (d, 9.0 + d * 0.414),
    ]

def dist_pt_to_seg(px, py, x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    l2 = dx * dx + dy * dy
    if l2 == 0:
        return math.hypot(px - x1, py - y1)
    t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / l2))
    return math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))

def inside_board(x, y, margin=2.0):
    if x < margin or x > 140.0 - margin or y < margin or y > 100.0 - margin:
        return False
    # Check 4 chamfer diagonals (9 mm chamfer -> x+y >= 9 + margin*sqrt2)
    m = 9.0 + margin * 1.4142
    if x + y < m: return False
    if (140.0 - x) + y < m: return False
    if x + (100.0 - y) < m: return False
    if (140.0 - x) + (100.0 - y) < m: return False
    return True

def main():
    print("Loading placed board...")
    board = pcbnew.LoadBoard(IN_PCB)

    # Clear any pre-existing tracks/zones just in case of re-run
    for t in list(board.GetTracks()):
        board.Remove(t)
    for z in list(board.Zones()):
        board.Remove(z)

    print("Importing Specctra SES (headless parser):", SES_FILE)
    ses_txt = open(SES_FILE, "r", encoding="utf-8").read()
    # Extract (routes ...) block
    routes_idx = ses_txt.find("(routes")
    assert routes_idx != -1, "No (routes section in SES"
    routes_txt = ses_txt[routes_idx:]
    # Resolution: (resolution um 10) -> 1 unit = 0.1 um = 100 nm
    res_m = re.search(r'\(resolution\s+(\w+)\s+(\d+)\)', routes_txt)
    assert res_m and res_m.group(1) == "um", f"Unexpected SES resolution: {res_m.group(0) if res_m else None}"
    unit_nm = 1000 // int(res_m.group(2))  # 100 nm per unit when div=10

    # Parse padstack vias -> {name: (od_nm, drill_nm)}
    via_defs = {}
    for m in re.finditer(r'\(padstack\s+"([^"]+)"', routes_txt):
        vn = m.group(1)
        vm = re.search(r'(\d+):(\d+)_um', vn)
        if vm:
            via_defs[vn] = (int(vm.group(1)) * 1000, int(vm.group(2)) * 1000)

    # Extract (network_out ...) block using balanced parens
    def extract_sexpr(text, start_pos):
        depth = 0
        in_str = False
        for j in range(start_pos, len(text)):
            ch = text[j]
            if ch == '"' and (j == 0 or text[j-1] != '\\'):
                in_str = not in_str
            elif not in_str:
                if ch == '(':
                    depth += 1
                elif ch == ')':
                    depth -= 1
                    if depth == 0:
                        return text[start_pos:j+1], j+1
        raise ValueError("Unbalanced S-expression")

    def tokenize(sexpr):
        return re.findall(r'"[^"]*"|\(|\)|[^\s()]+', sexpr)

    net_out_pos = routes_txt.find("(network_out")
    assert net_out_pos != -1, "No (network_out in SES"
    net_out_blk, _ = extract_sexpr(routes_txt, net_out_pos)

    layer_map = {"F.Cu": pcbnew.F_Cu, "B.Cu": pcbnew.B_Cu}
    segs_added = 0
    vias_added = 0
    pos = net_out_blk.find("(net ")
    while pos != -1:
        nblk, nxt = extract_sexpr(net_out_blk, pos)
        # net name is first token after "(net"
        toks = tokenize(nblk)
        nname = toks[2].strip('"')
        net_obj = board.FindNet(nname)
        if net_obj is None:
            print(f"  WARN: SES net {nname!r} not found in board")
            pos = net_out_blk.find("(net ", nxt)
            continue

        # Parse (wire (path LAYER WIDTH x1 y1 x2 y2 ...))
        wpos = nblk.find("(wire")
        while wpos != -1:
            wblk, wnxt = extract_sexpr(nblk, wpos)
            ppos = wblk.find("(path ")
            if ppos != -1:
                pblk, _ = extract_sexpr(wblk, ppos)
                ptoks = tokenize(pblk)
                # ['(', 'path', layer, width, x1, y1, x2, y2, ..., ')']
                layer = layer_map[ptoks[2]]
                width_nm = int(round(float(ptoks[3]) * unit_nm))
                coords = [int(round(float(c) * unit_nm)) for c in ptoks[4:-1]]
                for k in range(0, len(coords) - 2, 2):
                    x1, y1 = coords[k], -coords[k + 1]
                    x2, y2 = coords[k + 2], -coords[k + 3]
                    if x1 == x2 and y1 == y2:
                        continue
                    tr = pcbnew.PCB_TRACK(board)
                    tr.SetLayer(layer)
                    tr.SetWidth(width_nm)
                    tr.SetStart(pcbnew.VECTOR2I(x1, y1))
                    tr.SetEnd(pcbnew.VECTOR2I(x2, y2))
                    tr.SetNet(net_obj)
                    board.Add(tr)
                    segs_added += 1
            wpos = nblk.find("(wire", wnxt)

        # Parse (via "padstack_name" x y)
        vpos = nblk.find("(via ")
        while vpos != -1:
            vblk, vnxt = extract_sexpr(nblk, vpos)
            vtoks = tokenize(vblk)
            vname = vtoks[2].strip('"')
            vx = int(round(float(vtoks[3]) * unit_nm))
            vy = -int(round(float(vtoks[4]) * unit_nm))
            od_nm, dr_nm = via_defs.get(vname, (600000, 300000))
            v = pcbnew.PCB_VIA(board)
            v.SetPosition(pcbnew.VECTOR2I(vx, vy))
            v.SetWidth(od_nm)
            v.SetDrill(dr_nm)
            v.SetViaType(pcbnew.VIATYPE_THROUGH)
            v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
            v.SetNet(net_obj)
            board.Add(v)
            vias_added += 1
            vpos = nblk.find("(via ", vnxt)

        pos = net_out_blk.find("(net ", nxt)

    print(f"Imported from SES: segments={segs_added}, vias={vias_added}")

    # Save checkpoint before adding zones (prevents losing routing if anything crashes)
    pcbnew.SaveBoard(CHECKPOINT_PCB, board)
    print("Saved checkpoint:", CHECKPOINT_PCB)

    # Reload clean board before zone creation
    board = pcbnew.LoadBoard(CHECKPOINT_PCB)
    gnd_net = board.FindNet("GND")
    assert gnd_net is not None, "GND net missing!"

    # Create solid GND copper zones on B.Cu and F.Cu
    pour_pts = inset_poly(EDGE_PTS, d=0.55)
    for layer, prio in [(pcbnew.B_Cu, 0), (pcbnew.F_Cu, 1)]:
        zone = pcbnew.ZONE(board)
        zone.SetLayer(layer)
        zone.SetNet(gnd_net)
        zone.SetAssignedPriority(prio)
        zone.SetLocalClearance(pcbnew.FromMM(0.22))
        zone.SetMinThickness(pcbnew.FromMM(0.22))
        zone.SetThermalReliefGap(pcbnew.FromMM(0.22))
        zone.SetThermalReliefSpokeWidth(pcbnew.FromMM(0.30))
        zone.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
        zone.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        zone.SetMinIslandArea(pcbnew.FromMM(10) * pcbnew.FromMM(10))
        outline = zone.Outline()
        outline.NewOutline()
        for px, py in pour_pts:
            outline.Append(pcbnew.FromMM(px), pcbnew.FromMM(py))
        board.Add(zone)

    # Collect obstacle geometry (pads + non-GND tracks + vias) for safe GND stitching vias
    obstacles_pt = []  # (x, y, radius_mm)
    obstacles_seg = [] # (x1, y1, x2, y2, halfw_mm)
    for fp in board.GetFootprints():
        for pad in fp.Pads():
            p = pad.GetPosition()
            sz = pad.GetSize()
            r = max(pcbnew.ToMM(sz.x), pcbnew.ToMM(sz.y)) / 2.0
            dr = max(pcbnew.ToMM(pad.GetDrillSize().x), pcbnew.ToMM(pad.GetDrillSize().y)) / 2.0
            obstacles_pt.append((pcbnew.ToMM(p.x), pcbnew.ToMM(p.y), max(r, dr)))
    for t in board.GetTracks():
        if t.GetClass() == "PCB_VIA":
            p = t.GetPosition()
            r = pcbnew.ToMM(t.GetWidth()) / 2.0
            obstacles_pt.append((pcbnew.ToMM(p.x), pcbnew.ToMM(p.y), r))
        elif t.GetClass() == "PCB_TRACK":
            s, e = t.GetStart(), t.GetEnd()
            hw = pcbnew.ToMM(t.GetWidth()) / 2.0
            obstacles_seg.append((pcbnew.ToMM(s.x), pcbnew.ToMM(s.y),
                                  pcbnew.ToMM(e.x), pcbnew.ToMM(e.y), hw))

    # Place clean GND stitching via grid (10 mm pitch, >=0.95 mm clearance to every non-self item)
    added_vias = 0
    via_od = 0.6
    via_drill = 0.3
    min_gap = 0.85  # generous clearance from copper & holes
    for gx in range(14, 130, 12):
        for gy in range(14, 92, 12):
            x, y = float(gx), float(gy)
            if not inside_board(x, y, margin=3.5):
                continue
            ok_pos = True
            for ox, oy, orad in obstacles_pt:
                if math.hypot(x - ox, y - oy) < (orad + via_od / 2.0 + min_gap):
                    ok_pos = False
                    break
            if not ok_pos:
                continue
            for x1, y1, x2, y2, hw in obstacles_seg:
                if dist_pt_to_seg(x, y, x1, y1, x2, y2) < (hw + via_od / 2.0 + min_gap):
                    ok_pos = False
                    break
            if not ok_pos:
                continue
            v = pcbnew.PCB_VIA(board)
            v.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
            v.SetWidth(pcbnew.FromMM(via_od))
            v.SetDrill(pcbnew.FromMM(via_drill))
            v.SetViaType(pcbnew.VIATYPE_THROUGH)
            v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
            v.SetNet(gnd_net)
            board.Add(v)
            obstacles_pt.append((x, y, via_od / 2.0))
            added_vias += 1
    print(f"Added {added_vias} GND stitching vias.")

    # Fill zones cleanly
    print("Filling copper zones...")
    filler = pcbnew.ZONE_FILLER(board)
    filler.Fill(board.Zones())

    pcbnew.SaveBoard(OUT_PCB, board)
    print("Saved finalized PCB:", OUT_PCB)

    # Reload cleanly and run official DRC report
    board2 = pcbnew.LoadBoard(OUT_PCB)
    pcbnew.WriteDRCReport(board2, DRC_OUT, pcbnew.EDA_UNITS_MILLIMETRES, True)
    drc = open(DRC_OUT).read()
    items = re.findall(r'^\[([^\]]+)\]: .*?\n\s+Rule: .*?; Severity: (\w+)', drc, re.M)
    print("\n=== FINAL OFFICIAL DRC SUMMARY ===")
    for (typ, sev), cnt in sorted(Counter(items).items()):
        print(f"  {sev:<8} {typ:<28} {cnt}")
    m = re.search(r'\*\* Found (\d+) unconnected pads \*\*', drc)
    print("Unconnected pads:", m.group(1) if m else "?")
    m2 = re.search(r'\*\* Found (\d+) Footprint errors \*\*', drc)
    print("Footprint errors:", m2.group(1) if m2 else "?")

if __name__ == "__main__":
    main()
