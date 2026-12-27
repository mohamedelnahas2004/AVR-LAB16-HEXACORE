# AVR-LAB16 HEXACORE — Complete Project Audit & File Classification

**Audit Date:** 2026-12-27  
**Audited Live Directory:** `/home/antigravity/AVR_LAB16_HEXACORE/` (**219** original regular files, **59.4 MB** uncompressed; **0** duplicate file hashes inside the project folder)  
**Compared Snapshot:** `AVR_LAB16_HEXACORE_COMPLETE.zip` (**145** files, extracted by user as `E:\AVR_LAB16_HEXACORE_COMPLETE`)  
**Audit Mode:** **Read-only.** Zero existing files were moved, renamed, deleted, or overwritten.

> [!WARNING]
> **CRITICAL SNAPSHOT DISCREPANCY (`E:\AVR_LAB16_HEXACORE_COMPLETE` vs Live Project):**
> The earlier `AVR_LAB16_HEXACORE_COMPLETE.zip` (created 13:53, **145 files**) is **MISSING 77 newer files** that exist in the live workspace and `AVR_LAB16_HEXACORE_MECHANICAL_PACKAGE.zip` — including the entire `Mechanical/` enclosure folder (`.scad`, `.stl`, 2 PDFs, CSV, preview), the `18.15 MB` `AVR_LAB16_HEXACORE_ASSEMBLY.step`, all 62 official KiCad 3D library files (`kicad_packages3d/`), the 4 powered-on/enclosed renders, `VISUALIZATION_NOTES.md`, and `scripts/generate_mechanical_package.py`. **Re-download/merge `AVR_LAB16_HEXACORE_MECHANICAL_PACKAGE.zip` + the 4 concept renders before publishing to GitHub** (or build a fresh unified release archive).

## 1. Audit Summary Counts

### By GitHub Upload Recommendation

| Recommendation | File Count | Notes |
|---|---:|---|
| `EXCLUDE` | **12** | |
| `EXCLUDE (or Release)` | **26** | |
| `OPTIONAL` | **72** | |
| `RECOMMENDED` | **22** | |
| `RECOMMENDED (LFS/Release)` | **1** | |
| `RECOMMENDED (or Release)` | **13** | |
| `REQUIRED` | **72** | |
| `REQUIRED (Replace)` | **1** | |
| **TOTAL (Original Live Files)** | **219** | **58.88 MiB** uncompressed |

### By Engineering Category

| Engineering Category | File Count |
|---|---:|
| 3D Models & CAD | **63** |
| Automation Scripts | **5** |
| Documentation | **1** |
| Electrical / PCB Design | **3** |
| Electronic Components & BOM | **1** |
| Engineering Documentation | **8** |
| Engineering Reports | **9** |
| Firmware & Embedded Software | **52** |
| Manufacturing Files | **16** |
| Mechanical Engineering | **5** |
| PCB Design | **1** |
| Project Images & Renders | **14** |
| Technical Drawings | **2** |
| Technical Drawings / Electrical | **2** |
| Temporary / Build Artifacts | **37** |

### Empty Directories Found

- `Libraries/Symbols/` — empty (all schematic symbols are standard KiCad 7.0.11 parts).
- `Libraries/Footprints/` — empty (all 37/37 unique footprints are standard KiCad 7.0.11 parts).
- `3D_Models/kicad_packages3d/Potentiometer_THT.3dshapes/` — empty (`Potentiometer_Bourns_3386P_Vertical` 3D model absent from KiCad 7.0.11 official library; `RV1`/`RV2` heights marked `UNKNOWN`).

### Additional Workspace Files Outside `AVR_LAB16_HEXACORE/`

| Path | Classification | Reason |
|---|---|---|
| `/home/antigravity/AVR_LAB16_HEXACORE_BACKUP/` (3 original KiCad files, ~832 KB) | `EXCLUDE` | Unmodified pre-repair recovery backup; keep offline, do NOT publish to root repo |
| `/home/antigravity/AVR_LAB16_HEXACORE_COMPLETE.zip` (4.16 MB, 145 files) | `EXCLUDE` (stale snapshot) | Older zip missing the 77 newer mechanical/3D/render files |
| `/home/antigravity/AVR_LAB16_HEXACORE_COMPLETE.zip.sha256` | `EXCLUDE` (stale snapshot) | Checksum for the older 145-file zip |
| `/home/antigravity/AVR_LAB16_HEXACORE_MECHANICAL_PACKAGE.zip` (9 files, 21.2 MB uncompressed) | `EXCLUDE` from Git (use Release) | Duplicate bundle of `Mechanical/` + `AVR_LAB16_HEXACORE_ASSEMBLY.step` |

## 2. Critical Cross-Document Engineering Findings (Verified During Audit)

1. **Fuse-bit documentation typo (`HFUSE = 0xC9` vs `0xD9`):** `Documentation/Programming_Guide.md` and the actual `B.SilkS` silkscreen (`HFUSE=0xC9`) are **correct** (`0xC9 = 1100_1001b`: `JTAGEN=1` disabled, `SPIEN=0` enabled, `CKOPT=0` full-swing crystal). However, `Engineering_Reports/ERC/Schematic_Audit.md` line 81 erroneously writes `HFUSE (0xD9)` (`CKOPT=1`, lower swing, not recommended for 16 MHz on ATmega16A), and lines 50–53 mistakenly say `requires JTAGEN=1` without reminding readers that `1` means *disabled* in AVR fuse polarity. **Fix before publishing.**
2. **3D model inventory staleness:** `3D_Models/3D_Model_Inventory.md` and `Documentation/PROJECT_STATUS.md` still state `kicad-packages3d` is not installed locally, even though 31/32 official `.step`/`.wrl` pairs (62 files) were later downloaded into `3D_Models/kicad_packages3d/` and `AVR_LAB16_HEXACORE_ASSEMBLY.step` was exported. Update those docs to match reality.
3. **`C6` reset capacitor DNP rule:** When `JP2` (`DTR_RST`) is closed for CH340C auto-reset, `C6` (100 nF) forms a 1:1 divider with `C13` (100 nF) and must be left **DNP** (already noted in BOM, `B.SilkS`, and `Schematic_Audit.md`).
4. **USB-C (`J2`) DRC status:** `Engineering_Reports/DRC/DRC_Report.txt` reports **`0` unconnected pads, `0` shorts, `0` clearance/courtyard/silkscreen/footprint errors**, plus **`4× hole_clearance`** (`0.1944 mm` vs `0.2500 mm` rule on official KiCad `USB4105` NPTH locating pegs — within `≥0.15 mm` fab capability) and **`4× starved_thermal`** (single-spoke on `J8.1`, `D10.1`, `U4.2`, `U4.7` — already electrically connected). **Do not call the PCB "production-ready"** until physical prototype testing and fab review pass.
5. **Enclosure fastening & LCD bezel gap:** `Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE.scad` has **4× M3 PCB standoffs** on the bottom floor, **no lid-to-base clamping screws/tabs yet**, and **only a `J9` 1×16 pass-through slot** (no LCD bezel/standoffs). By contrast, `HEXACORE_ENCLOSED_PRODUCT.png` conceptually depicts 4 top lid screws not yet modeled in SCAD. Document clearly.
6. **AI hero render micro-text artifacts:** `3D_Renders/HEXACORE_POWERED_ON_HERO.png` is visually compelling but shows tiny AI-synthesized text distortions (`ATWEGA16A-PU`, `ISPRSN`, `PORTO`, `FONCE`) and an extra blue trimmer near `SW2`. Always label it as a **conceptual visualization**, never a photograph.
7. **KiCad 3D environment variable mix:** `AVR_LAB16_HEXACORE.kicad_pcb` contains `84× ${KICAD6_3DMODEL_DIR}` and `3× ${KICAD7_3DMODEL_DIR}` references (works in KiCad 7 when aliased; warn KiCad 8/9 users to map `KICAD6_3DMODEL_DIR`).
8. **No `eeschema` GUI ERC file:** KiCad 7.0.11 CLI lacks `sch erc`. Only `kicad-cli sch export netlist` + custom parity audit exists.
9. **Zero physical hardware testing:** Neither the PCB nor firmware nor enclosure has been physically fabricated, assembled, flashed, or bench-tested.

## 3. Complete File-by-File Classification Table (All 219 Original Files)

| File/Folder | Size (B) | In `COMPLETE.zip`? | Engineering Category | Upload to GitHub? | Reason | Priority |
|---|---:|---|---|---|---|---|
| `3D_Models/3D_Model_Inventory.md` | 6,410 | YES | Engineering Reports | **REQUIRED** | Lists all 32 official KiCad 3D model refs (update VM-status note after local download) | `P1` |
| `3D_Models/AVR_LAB16_HEXACORE_ASSEMBLY.step` | 18,152,501 | **NO** *(added later)* | 3D Models & CAD | **RECOMMENDED (LFS/Release)** | Real 18.15 MB Open CASCADE STEP export of assembled PCB; ideal via GitHub Release or Git LFS (under GitHub 100 MB limit, 18 MB direct works too) | `P1` |
| `3D_Models/kicad_packages3d/Button_Switch_THT.3dshapes/SW_DIP_SPSTx08_Slide_9.78x22.5mm_W7.62mm_P2.54mm.step` | 414,077 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Button_Switch_THT.3dshapes/SW_DIP_SPSTx08_Slide_9.78x22.5mm_W7.62mm_P2.54mm.wrl` | 82,951 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Button_Switch_THT.3dshapes/SW_PUSH_6mm.step` | 179,934 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Button_Switch_THT.3dshapes/SW_PUSH_6mm.wrl` | 83,618 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Button_Switch_THT.3dshapes/SW_Slide_SPDT_Straight_CK_OS102011MS2Q.step` | 324,539 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Button_Switch_THT.3dshapes/SW_Slide_SPDT_Straight_CK_OS102011MS2Q.wrl` | 149,072 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Buzzer_Beeper.3dshapes/Buzzer_12x9.5RM7.6.step` | 20,394 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Buzzer_Beeper.3dshapes/Buzzer_12x9.5RM7.6.wrl` | 89,149 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Capacitor_SMD.3dshapes/C_0805_2012Metric.step` | 43,618 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Capacitor_SMD.3dshapes/C_0805_2012Metric.wrl` | 18,015 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Capacitor_THT.3dshapes/CP_Radial_D6.3mm_P2.50mm.step` | 122,699 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Capacitor_THT.3dshapes/CP_Radial_D6.3mm_P2.50mm.wrl` | 78,627 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Capacitor_THT.3dshapes/C_Disc_D5.0mm_W2.5mm_P2.50mm.step` | 29,338 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Capacitor_THT.3dshapes/C_Disc_D5.0mm_W2.5mm_P2.50mm.wrl` | 32,735 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_BarrelJack.3dshapes/BarrelJack_Horizontal.step` | 118,861 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_BarrelJack.3dshapes/BarrelJack_Horizontal.wrl` | 387,606 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_IDC.3dshapes/IDC-Header_2x05_P2.54mm_Vertical.step` | 320,579 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_IDC.3dshapes/IDC-Header_2x05_P2.54mm_Vertical.wrl` | 67,270 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x02_P2.54mm_Vertical.step` | 75,616 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x02_P2.54mm_Vertical.wrl` | 15,426 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x03_P2.54mm_Vertical.step` | 110,633 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x03_P2.54mm_Vertical.wrl` | 21,880 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x04_P2.54mm_Vertical.step` | 145,684 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x04_P2.54mm_Vertical.wrl` | 28,321 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x06_P2.54mm_Vertical.step` | 215,953 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x06_P2.54mm_Vertical.wrl` | 41,225 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x10_P2.54mm_Vertical.step` | 356,629 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x10_P2.54mm_Vertical.wrl` | 67,067 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_2x02_P2.54mm_Vertical.step` | 125,561 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_2x02_P2.54mm_Vertical.wrl` | 24,488 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_2x03_P2.54mm_Vertical.step` | 185,520 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinHeader_2.54mm.3dshapes/PinHeader_2x03_P2.54mm_Vertical.wrl` | 35,493 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinSocket_2.54mm.3dshapes/PinSocket_1x16_P2.54mm_Vertical.step` | 839,171 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_PinSocket_2.54mm.3dshapes/PinSocket_1x16_P2.54mm_Vertical.wrl` | 143,311 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Connector_USB.3dshapes/USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal.step` | 1,059,856 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Connector_USB.3dshapes/USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal.wrl` | 367,162 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Crystal.3dshapes/Crystal_HC49-U_Vertical.step` | 41,010 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Crystal.3dshapes/Crystal_HC49-U_Vertical.wrl` | 53,614 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Diode_THT.3dshapes/D_DO-35_SOD27_P7.62mm_Horizontal.step` | 21,712 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Diode_THT.3dshapes/D_DO-35_SOD27_P7.62mm_Horizontal.wrl` | 74,174 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Diode_THT.3dshapes/D_DO-41_SOD81_P7.62mm_Horizontal.step` | 21,188 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Diode_THT.3dshapes/D_DO-41_SOD81_P7.62mm_Horizontal.wrl` | 58,694 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Fuse.3dshapes/Fuse_1206_3216Metric.step` | 40,429 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Fuse.3dshapes/Fuse_1206_3216Metric.wrl` | 14,807 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Inductor_THT.3dshapes/L_Axial_L6.6mm_D2.7mm_P10.16mm_Horizontal_Vishay_IM-2.step` | 224,036 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Inductor_THT.3dshapes/L_Axial_L6.6mm_D2.7mm_P10.16mm_Horizontal_Vishay_IM-2.wrl` | 232,224 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/LED_THT.3dshapes/LED_D3.0mm.step` | 24,358 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/LED_THT.3dshapes/LED_D3.0mm.wrl` | 36,129 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Package_DIP.3dshapes/DIP-40_W15.24mm_Socket.step` | 758,718 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Package_DIP.3dshapes/DIP-40_W15.24mm_Socket.wrl` | 876,177 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Package_DIP.3dshapes/DIP-8_W7.62mm_Socket.step` | 187,620 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Package_DIP.3dshapes/DIP-8_W7.62mm_Socket.wrl` | 182,695 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Package_SO.3dshapes/SOIC-16_3.9x9.9mm_P1.27mm.step` | 448,354 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Package_SO.3dshapes/SOIC-16_3.9x9.9mm_P1.27mm.wrl` | 124,574 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Package_TO_SOT_THT.3dshapes/TO-220-3_Vertical.step` | 85,145 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Package_TO_SOT_THT.3dshapes/TO-220-3_Vertical.wrl` | 29,081 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Package_TO_SOT_THT.3dshapes/TO-92_Inline_Wide.step` | 41,814 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Package_TO_SOT_THT.3dshapes/TO-92_Inline_Wide.wrl` | 24,020 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Resistor_SMD.3dshapes/R_0805_2012Metric.step` | 40,592 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Resistor_SMD.3dshapes/R_0805_2012Metric.wrl` | 14,831 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Models/kicad_packages3d/Resistor_THT.3dshapes/R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal.step` | 47,008 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library STEP copy (5.7 MB total .step/.wrl); users with KiCad installed already have these; keep only if offline portability desired (or fetch via script) | `P3` |
| `3D_Models/kicad_packages3d/Resistor_THT.3dshapes/R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal.wrl` | 97,920 | **NO** *(added later)* | 3D Models & CAD | **OPTIONAL** | Standard KiCad 7.0.11 library WRL copy; already referenced via ${KICAD6/7_3DMODEL_DIR} | `P3` |
| `3D_Renders/3D_Bottom_View.png` | 376,798 | YES | Project Images & Renders | **REQUIRED** | Exact geometric inspection render generated from live .kicad_pcb | `P0` |
| `3D_Renders/3D_Isometric_View.png` | 475,080 | YES | Project Images & Renders | **REQUIRED** | Exact geometric inspection render generated from live .kicad_pcb | `P0` |
| `3D_Renders/3D_Top_View.png` | 382,473 | YES | Project Images & Renders | **REQUIRED** | Exact geometric inspection render generated from live .kicad_pcb | `P0` |
| `3D_Renders/HEXACORE_ENCLOSED_PRODUCT.png` | 3,572,773 | **NO** *(added later)* | Project Images & Renders | **RECOMMENDED** | Conceptual AI-generated product visualization (3.5–4.0 MB; clearly label as non-photographic concept) | `P2` |
| `3D_Renders/HEXACORE_LAB_ENVIRONMENT.png` | 4,028,014 | **NO** *(added later)* | Project Images & Renders | **RECOMMENDED** | Conceptual AI-generated product visualization (3.5–4.0 MB; clearly label as non-photographic concept) | `P2` |
| `3D_Renders/HEXACORE_POWERED_ON_HERO.png` | 3,752,329 | **NO** *(added later)* | Project Images & Renders | **RECOMMENDED** | Conceptual AI-generated product visualization (3.5–4.0 MB; clearly label as non-photographic concept) | `P2` |
| `3D_Renders/HEXACORE_TECHNICAL_TOP.png` | 3,566,605 | **NO** *(added later)* | Project Images & Renders | **RECOMMENDED** | Conceptual AI-generated product visualization (3.5–4.0 MB; clearly label as non-photographic concept) | `P2` |
| `3D_Renders/VISUALIZATION_NOTES.md` | 2,657 | **NO** *(added later)* | Engineering Documentation | **RECOMMENDED** | Honesty & micro-text disclaimer notes for conceptual AI renders | `P1` |
| `3D_Renders/baseline_pcb.svg` | 861,945 | YES | Project Images & Renders | **OPTIONAL** | Historical before/after layout audit graphics (optional engineering diary) | `P3` |
| `3D_Renders/baseline_placement.png` | 89,154 | YES | Project Images & Renders | **OPTIONAL** | Historical before/after layout audit graphics (optional engineering diary) | `P3` |
| `3D_Renders/fixed_placement.png` | 86,086 | YES | Project Images & Renders | **OPTIONAL** | Historical before/after layout audit graphics (optional engineering diary) | `P3` |
| `3D_Renders/pcb_all_layers_official.svg` | 1,783,465 | YES | Project Images & Renders | **OPTIONAL** | Large official KiCad SVG plot (0.97–1.78 MB); redundant with PNG renders unless zoomed vectors needed | `P3` |
| `3D_Renders/pcb_bottom_official.svg` | 974,015 | YES | Project Images & Renders | **OPTIONAL** | Large official KiCad SVG plot (0.97–1.78 MB); redundant with PNG renders unless zoomed vectors needed | `P3` |
| `3D_Renders/pcb_top_official.svg` | 1,182,933 | YES | Project Images & Renders | **OPTIONAL** | Large official KiCad SVG plot (0.97–1.78 MB); redundant with PNG renders unless zoomed vectors needed | `P3` |
| `Documentation/AVR_LAB16_HEXACORE.svg` | 2,531,451 | YES | Technical Drawings / Electrical | **REQUIRED** | Exported KiCad schematic PDF/SVG for viewing without KiCad | `P0` |
| `Documentation/AVR_LAB16_HEXACORE_Schematic.pdf` | 816,994 | YES | Technical Drawings / Electrical | **REQUIRED** | Exported KiCad schematic PDF/SVG for viewing without KiCad | `P0` |
| `Documentation/BOM.md` | 8,472 | YES | Engineering Documentation | **REQUIRED** | Core technical reference doc (note HFUSE typo fix needed in Schematic_Audit.md) | `P0` |
| `Documentation/Firmware_Guide.md` | 1,868 | YES | Engineering Documentation | **REQUIRED** | Core technical reference doc (note HFUSE typo fix needed in Schematic_Audit.md) | `P0` |
| `Documentation/Hardware_Architecture.md` | 3,248 | YES | Engineering Documentation | **REQUIRED** | Core technical reference doc (note HFUSE typo fix needed in Schematic_Audit.md) | `P0` |
| `Documentation/MCU_Pin_Map.md` | 4,374 | YES | Engineering Documentation | **REQUIRED** | Core technical reference doc (note HFUSE typo fix needed in Schematic_Audit.md) | `P0` |
| `Documentation/PROJECT_STATUS.md` | 4,025 | YES | Engineering Documentation | **REQUIRED** | Core technical reference doc (note HFUSE typo fix needed in Schematic_Audit.md) | `P0` |
| `Documentation/Programming_Guide.md` | 2,884 | YES | Engineering Documentation | **REQUIRED** | Core technical reference doc (note HFUSE typo fix needed in Schematic_Audit.md) | `P0` |
| `Documentation/Troubleshooting.md` | 2,145 | YES | Engineering Documentation | **REQUIRED** | Core technical reference doc (note HFUSE typo fix needed in Schematic_Audit.md) | `P0` |
| `Engineering_Reports/DRC/DRC_Report.txt` | 18,017 | YES | Engineering Reports | **REQUIRED** | Final official pcbnew DRC report (transparently documents 4 hole_clearance + 4 starved_thermal) | `P0` |
| `Engineering_Reports/DRC/baseline_drc.txt` | 93,369 | YES | Engineering Reports | **OPTIONAL** | Historical baseline/placed intermediate DRC snapshot (useful for audit trail, optional in repo) | `P3` |
| `Engineering_Reports/DRC/placed_drc.txt` | 68,076 | YES | Engineering Reports | **OPTIONAL** | Historical baseline/placed intermediate DRC snapshot (useful for audit trail, optional in repo) | `P3` |
| `Engineering_Reports/ERC/Schematic_Audit.md` | 8,058 | YES | Engineering Reports | **REQUIRED** | Official netlist / audit / footprint / build / hardware validation report | `P0` |
| `Engineering_Reports/ERC/baseline_netlist.net` | 134,618 | YES | Engineering Reports | **REQUIRED** | Official netlist / audit / footprint / build / hardware validation report | `P0` |
| `Engineering_Reports/Firmware_Build/Firmware_Build_Report.txt` | 21,937 | YES | Engineering Reports | **REQUIRED** | Official netlist / audit / footprint / build / hardware validation report | `P0` |
| `Engineering_Reports/Footprint_Verification/Footprint_Verification.md` | 8,352 | YES | Engineering Reports | **REQUIRED** | Official netlist / audit / footprint / build / hardware validation report | `P0` |
| `Engineering_Reports/Hardware_Validation/Hardware_Validation.md` | 4,392 | YES | Engineering Reports | **REQUIRED** | Official netlist / audit / footprint / build / hardware validation report | `P0` |
| `Firmware/Makefile/Makefile` | 2,272 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/README.md` | 2,488 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/01_gpio_test/main.c` | 550 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/02_led_blink/main.c` | 339 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/03_button_led/main.c` | 951 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/04_timer_interrupt/main.c` | 770 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/05_pwm_servo/main.c` | 724 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/06_adc_monitor/main.c` | 1,304 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/07_uart_echo/main.c` | 729 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/08_spi_loopback/main.c` | 950 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/09_i2c_eeprom/main.c` | 1,549 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/10_lcd_display/main.c` | 915 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/11_external_interrupts/main.c` | 1,728 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/12_buzzer_melody/main.c` | 666 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/applications/13_hexacore_demo/main.c` | 5,532 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/build/01_gpio_test.elf` | 8,216 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/01_gpio_test.hex` | 3,327 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/01_gpio_test.map` | 42,496 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/02_led_blink.elf` | 8,260 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/02_led_blink.hex` | 3,487 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/02_led_blink.map` | 42,488 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/03_button_led.elf` | 8,508 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/03_button_led.hex` | 4,035 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/03_button_led.map` | 42,548 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/04_timer_interrupt.elf` | 8,468 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/04_timer_interrupt.hex` | 3,875 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/04_timer_interrupt.map` | 42,627 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/05_pwm_servo.elf` | 8,220 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/05_pwm_servo.hex` | 3,548 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/05_pwm_servo.map` | 42,712 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/06_adc_monitor.elf` | 9,556 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/06_adc_monitor.hex` | 5,659 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/06_adc_monitor.map` | 44,442 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/07_uart_echo.elf` | 8,740 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/07_uart_echo.hex` | 4,125 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/07_uart_echo.map` | 42,920 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/08_spi_loopback.elf` | 8,828 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/08_spi_loopback.hex` | 4,297 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/08_spi_loopback.map` | 43,020 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/09_i2c_eeprom.elf` | 10,484 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/09_i2c_eeprom.hex` | 7,700 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/09_i2c_eeprom.map` | 43,732 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/10_lcd_display.elf` | 9,572 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/10_lcd_display.hex` | 5,643 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/10_lcd_display.map` | 43,227 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/11_external_interrupts.elf` | 9,312 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/11_external_interrupts.hex` | 5,164 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/11_external_interrupts.map` | 43,351 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/12_buzzer_melody.elf` | 9,032 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/12_buzzer_melody.hex` | 4,366 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/12_buzzer_melody.map` | 43,027 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/13_hexacore_demo.elf` | 14,436 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/13_hexacore_demo.hex` | 13,763 | YES | Firmware & Embedded Software | **RECOMMENDED (or Release)** | Pre-compiled Intel HEX ready for direct avrdude flashing without toolchain (13 apps, 3–14 KB each) | `P1` |
| `Firmware/build/13_hexacore_demo.map` | 48,447 | YES | Temporary / Build Artifacts | **EXCLUDE (or Release)** | Reproducible compiler output from avr-gcc; exclude via .gitignore or attach to GitHub Releases | `EXCLUDE` |
| `Firmware/build/drv_adc.o` | 2,388 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_at24c32.o` | 2,584 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_buzzer.o` | 1,568 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_extint.o` | 3,124 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_gpio.o` | 2,872 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_lcd16x2.o` | 3,728 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_lm35.o` | 1,144 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_spi.o` | 1,768 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_timer.o` | 5,456 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_twi.o` | 2,960 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/build/drv_uart.o` | 4,172 | YES | Temporary / Build Artifacts | **EXCLUDE** | Intermediate object file rebuilt by make; always exclude via .gitignore | `EXCLUDE` |
| `Firmware/drivers/adc.c` | 1,446 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/at24c32.c` | 1,993 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/buzzer.c` | 1,124 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/extint.c` | 1,791 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/gpio.c` | 1,909 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/lcd16x2.c` | 2,625 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/lm35.c` | 420 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/spi.c` | 1,403 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/timer.c` | 3,189 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/twi.c` | 2,377 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/drivers/uart.c` | 2,766 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/adc.h` | 915 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/at24c32.h` | 587 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/board_config.h` | 3,946 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/buzzer.h` | 314 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/extint.h` | 600 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/gpio.h` | 716 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/hexacore_types.h` | 483 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/lcd16x2.h` | 537 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/lm35.h` | 371 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/spi.h` | 823 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/timer.h` | 1,599 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/twi.h` | 444 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `Firmware/include/uart.h` | 544 | YES | Firmware & Embedded Software | **REQUIRED** | Pure Embedded C source, header, Makefile, or firmware README | `P0` |
| `KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb` | 2,009,462 | YES | Electrical / PCB Design | **REQUIRED** | Native editable KiCad 7.0.11 source project file | `P0` |
| `KiCad_Project/AVR_LAB16_HEXACORE.kicad_prl` | 1,181 | YES | PCB Design | **EXCLUDE** | Local KiCad user UI/layer preference file; changes per workstation (.gitignore) | `EXCLUDE` |
| `KiCad_Project/AVR_LAB16_HEXACORE.kicad_pro` | 7,656 | YES | Electrical / PCB Design | **REQUIRED** | Native editable KiCad 7.0.11 source project file | `P0` |
| `KiCad_Project/AVR_LAB16_HEXACORE.kicad_sch` | 379,012 | YES | Electrical / PCB Design | **REQUIRED** | Native editable KiCad 7.0.11 source project file | `P0` |
| `Manufacturing/AVR_LAB16_HEXACORE_Gerbers_Drill.zip` | 387,025 | YES | Manufacturing Files | **REQUIRED** | Ready-to-upload fabrication archive (14 Gerber + Drill files, 387 KB) | `P0` |
| `Manufacturing/BOM/AVR_LAB16_HEXACORE_BOM.csv` | 5,530 | YES | Electronic Components & BOM | **REQUIRED** | Complete BOM CSV (65 lines, 95 entries, MPN specs & C6 DNP note) | `P0` |
| `Manufacturing/Drill/AVR_LAB16_HEXACORE-NPTH-drl_map.gbr` | 39,555 | YES | Manufacturing Files | **OPTIONAL** | Drill map Gerber preview (included in Gerbers_Drill.zip) | `P3` |
| `Manufacturing/Drill/AVR_LAB16_HEXACORE-NPTH.drl` | 510 | YES | Manufacturing Files | **RECOMMENDED** | Excellon NC drill file (included in Gerbers_Drill.zip) | `P2` |
| `Manufacturing/Drill/AVR_LAB16_HEXACORE-PTH-drl_map.gbr` | 179,118 | YES | Manufacturing Files | **OPTIONAL** | Drill map Gerber preview (included in Gerbers_Drill.zip) | `P3` |
| `Manufacturing/Drill/AVR_LAB16_HEXACORE-PTH.drl` | 5,865 | YES | Manufacturing Files | **RECOMMENDED** | Excellon NC drill file (included in Gerbers_Drill.zip) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-B_Cu.gbl` | 558,956 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-B_Mask.gbs` | 11,924 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-B_Paste.gbp` | 488 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-B_Silkscreen.gbo` | 67,307 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-Edge_Cuts.gm1` | 846 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-F_Cu.gtl` | 573,910 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-F_Mask.gts` | 13,776 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-F_Paste.gtp` | 3,065 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-F_Silkscreen.gto` | 229,127 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Gerbers/AVR_LAB16_HEXACORE-job.gbrjob` | 2,678 | YES | Manufacturing Files | **RECOMMENDED** | Individual Gerber / job file (redundant with Gerbers_Drill.zip, useful for direct inspection/diffs) | `P2` |
| `Manufacturing/Pick_and_Place/AVR_LAB16_HEXACORE_Top_CPL.csv` | 7,189 | YES | Manufacturing Files | **REQUIRED** | Top CPL pick-and-place CSV for SMT/assembly quoting | `P0` |
| `Mechanical/AVR_LAB16_HEXACORE_COMPONENT_COORDINATES.csv` | 19,142 | **NO** *(added later)* | Mechanical Engineering | **REQUIRED** | 95-component coordinate, span & CAD height table (incl. UNKNOWN flags on RV1/RV2) | `P1` |
| `Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE.scad` | 4,990 | **NO** *(added later)* | Mechanical Engineering | **REQUIRED** | Editable parametric OpenSCAD source for 2-piece protective enclosure | `P0` |
| `Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE_ASSEMBLY.stl` | 830,405 | **NO** *(added later)* | Mechanical Engineering | **REQUIRED** | 3D-printable ASCII STL mesh generated from ENCLOSURE.scad (1,260–5,124 triangles) | `P1` |
| `Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE_BOTTOM.stl` | 200,708 | **NO** *(added later)* | Mechanical Engineering | **REQUIRED** | 3D-printable ASCII STL mesh generated from ENCLOSURE.scad (1,260–5,124 triangles) | `P1` |
| `Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE_LAYOUT.pdf` | 222,919 | **NO** *(added later)* | Technical Drawings | **REQUIRED** | Dimensioned mechanical drawing / enclosure cutout layout PDF | `P0` |
| `Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE_TOP.stl` | 688,042 | **NO** *(added later)* | Mechanical Engineering | **REQUIRED** | 3D-printable ASCII STL mesh generated from ENCLOSURE.scad (1,260–5,124 triangles) | `P1` |
| `Mechanical/AVR_LAB16_HEXACORE_MECHANICAL_DIMENSIONS.pdf` | 1,057,815 | **NO** *(added later)* | Technical Drawings | **REQUIRED** | Dimensioned mechanical drawing / enclosure cutout layout PDF | `P0` |
| `Mechanical/ENCLOSURE_3D_PREVIEW.png` | 49,609 | **NO** *(added later)* | Project Images & Renders | **REQUIRED** | Authoritative OpenSCAD enclosure CAD geometry preview (1600×1000) | `P1` |
| `README.md` | 3,249 | YES | Documentation | **REQUIRED (Replace)** | Replaced by upgraded root GitHub README.md (see GitHub_Publishing/README.md) | `P0` |
| `scripts/export_manufacturing.py` | 3,390 | YES | Automation Scripts | **RECOMMENDED** | Python engineering automation script for reproducibility | `P1` |
| `scripts/finalize_pcb.py` | 11,564 | YES | Automation Scripts | **RECOMMENDED** | Python engineering automation script for reproducibility | `P1` |
| `scripts/fix_placement.py` | 14,663 | YES | Automation Scripts | **RECOMMENDED** | Python engineering automation script for reproducibility | `P1` |
| `scripts/generate_mechanical_package.py` | 40,906 | **NO** *(added later)* | Automation Scripts | **RECOMMENDED** | Python engineering automation script for reproducibility | `P1` |
| `scripts/render_pcb_views.py` | 13,422 | YES | Automation Scripts | **RECOMMENDED** | Python engineering automation script for reproducibility | `P1` |

## 4. Packaging Strategy: Direct Upload vs ZIP vs Git LFS/Releases vs `.gitignore`

- **Upload Directly to Git:** All editable KiCad source files, `Mechanical/*.scad` + `*.stl` + drawings/CSV, `Firmware/` source/headers/Makefile, `Documentation/` docs + schematic PDF/SVG, `Engineering_Reports/`, `scripts/`, `Manufacturing/BOM/` + `Pick_and_Place/`, `3D_Renders/3D_*.png` geometric views, and `Documentation/GitHub_Assets/`.
- **Keep Compressed as ZIP:** `Manufacturing/AVR_LAB16_HEXACORE_Gerbers_Drill.zip` (387 KB — direct fab upload!). Optionally keep `Firmware/build/*.hex` directly in Git (only 68 KB total for all 13 apps!) or bundle in a GitHub Release.
- **GitHub Releases (or Git LFS) — Recommended for Large Binaries:** `3D_Models/AVR_LAB16_HEXACORE_ASSEMBLY.step` (`18.15 MB`), `3D_Models/kicad_packages3d/` (`~10 MB` of duplicated official KiCad library models — better documented as a dependency than committed, unless offline mirroring is required), and precompiled `*.elf`/`*.map` debug artifacts.
- **Exclude via `.gitignore`:** `KiCad_Project/*.kicad_prl`, KiCad backups/locks (`*-backups/`, `*.lck`, `fp-info-cache`), `Firmware/build/*.o`, `Firmware/build/*.elf`, `Firmware/build/*.map`, OS/IDE metadata (`.DS_Store`, `Thumbs.db`, `.vscode/`, `__pycache__/`), and stale duplicate top-level archives (`COMPLETE.zip`, `MECHANICAL_PACKAGE.zip`, `*_BACKUP/`).
