# AVR-LAB16 HEXACORE — GitHub Upload Checklist

## 1. Pre-Upload Sync & Corrections (Do First!)

- [ ] **Sync all 77 missing files** from the live workspace / `AVR_LAB16_HEXACORE_MECHANICAL_PACKAGE.zip` into your local folder (`E:\AVR_LAB16_HEXACORE_COMPLETE` currently only has the older 145-file snapshot!).
- [ ] **Fix fuse typo** in `Engineering_Reports/ERC/Schematic_Audit.md` line 81: change `HFUSE (0xD9)` → **`HFUSE (0xC9)`** (and clarify AVR fuse bit polarity: `JTAGEN=1` = *disabled*).
- [ ] **Update stale 3D note** in `3D_Models/3D_Model_Inventory.md` and `Documentation/PROJECT_STATUS.md` so they reflect that `AVR_LAB16_HEXACORE_ASSEMBLY.step` now exists.
- [ ] **Copy `GitHub_Publishing/README.md`** to repository root `README.md` (backing up the old 34-line archive README if wanted).
- [ ] **Copy `GitHub_Publishing/.gitignore`** to repository root `.gitignore`.
- [ ] **Keep `Documentation/GitHub_Assets/`** intact (all 9 visual assets linked by `README.md`).
- [ ] **Choose and add a `LICENSE` file** (see recommendations in `README.md` §19 — e.g., CERN-OHL-P v2 for hardware/mechanical + MIT for firmware).

## 2. Exact Files & Folders to UPLOAD Directly to Git

- [ ] `README.md`, `.gitignore`, `LICENSE` (once chosen)
- [ ] `KiCad_Project/AVR_LAB16_HEXACORE.kicad_pro`, `.kicad_sch`, `.kicad_pcb`
- [ ] `Manufacturing/AVR_LAB16_HEXACORE_Gerbers_Drill.zip` *(387 KB fab upload bundle)*
- [ ] `Manufacturing/Gerbers/*` (10 files) & `Manufacturing/Drill/*` (4 files)
- [ ] `Manufacturing/BOM/AVR_LAB16_HEXACORE_BOM.csv`
- [ ] `Manufacturing/Pick_and_Place/AVR_LAB16_HEXACORE_Top_CPL.csv`
- [ ] `Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE.scad`
- [ ] `Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE_{BOTTOM,TOP,ASSEMBLY}.stl`
- [ ] `Mechanical/AVR_LAB16_HEXACORE_MECHANICAL_DIMENSIONS.pdf` & `ENCLOSURE_LAYOUT.pdf`
- [ ] `Mechanical/AVR_LAB16_HEXACORE_COMPONENT_COORDINATES.csv` & `ENCLOSURE_3D_PREVIEW.png`
- [ ] `Firmware/README.md`, `Firmware/Makefile/Makefile`, `Firmware/include/*`, `Firmware/drivers/*`, `Firmware/applications/*`
- [ ] `Firmware/build/*.hex` *(13 pre-compiled Intel HEX files, ~68 KB total)*
- [ ] `Documentation/*` *(all 7 `.md` docs + schematic PDF + schematic SVG + `GitHub_Assets/`)*
- [ ] `Engineering_Reports/ERC/Schematic_Audit.md` + `baseline_netlist.net`
- [ ] `Engineering_Reports/DRC/DRC_Report.txt`
- [ ] `Engineering_Reports/Footprint_Verification/Footprint_Verification.md`
- [ ] `Engineering_Reports/Firmware_Build/Firmware_Build_Report.txt`
- [ ] `Engineering_Reports/Hardware_Validation/Hardware_Validation.md`
- [ ] `3D_Models/3D_Model_Inventory.md`
- [ ] `3D_Renders/3D_Top_View.png`, `3D_Bottom_View.png`, `3D_Isometric_View.png`, `VISUALIZATION_NOTES.md`
- [ ] `3D_Renders/HEXACORE_*.png` *(recommended if keeping full-res conceptual renders; clearly labeled)*
- [ ] `scripts/*.py` *(all 5 automation scripts)*

## 3. Recommended for GitHub Releases (or Git LFS) — NOT Regular Git

- [ ] `3D_Models/AVR_LAB16_HEXACORE_ASSEMBLY.step` (`18.15 MB` — works in Git but bloats repo history; ideal as a `v1.0.0` Release asset or Git LFS object)
- [ ] `Firmware/build/*.elf` & `*.map` *(optional debug/size artifacts for Release asset)*
- [ ] `Manufacturing/AVR_LAB16_HEXACORE_Gerbers_Drill.zip` *(also attach as a convenient Release download alongside the tracked copy)*

## 4. Files to EXCLUDE from GitHub

- [ ] `KiCad_Project/AVR_LAB16_HEXACORE.kicad_prl` *(local UI prefs)*
- [ ] `3D_Models/kicad_packages3d/` *(62 duplicated standard KiCad library files, ~10 MB)*
- [ ] `Firmware/build/*.o`, `*.elf`, `*.map` *(reproducible build artifacts)*
- [ ] `AVR_LAB16_HEXACORE_BACKUP/` *(pre-repair backup outside repo)*
- [ ] `AVR_LAB16_HEXACORE_COMPLETE.zip` (+ `.sha256`) & `AVR_LAB16_HEXACORE_MECHANICAL_PACKAGE.zip` *(duplicate outer snapshots)*
- [ ] Optional trims to save ~8 MB: `Engineering_Reports/DRC/{baseline,placed}_drc.txt`, `3D_Renders/{baseline_placement,fixed_placement}.png`, `3D_Renders/baseline_pcb.svg`, `3D_Renders/pcb_*_official.svg`

## 5. Final Verification Before Making Repo Public

- [ ] Verify **no secrets, API keys, tokens, or personal emails/paths** appear in committed files (note: `DRC_Report.txt` and `Firmware_Build_Report.txt` contain `/home/antigravity/...` VM build paths — harmless, optionally note or sanitize).
- [ ] Verify **zero broken relative links or image paths** in `README.md` on GitHub preview.
- [ ] Verify **honesty badges/status table** accurately states: *Designed / Compiled / Software-Checked — **NOT** Physically Assembled or Bench-Tested*.
- [ ] Verify **conceptual AI renders** are explicitly captioned as non-photographic visualizations.
- [ ] Verify **no fake `LICENSE`** was committed until you choose one.
- [ ] Verify **README warns** about: (1) `C6` DNP with `JP2`, (2) `HFUSE=0xC9` to free `PC2–PC5` for LCD, (3) `J2` USB4105 `0.1944 mm` NPTH clearance, and (4) `ENCLOSURE.scad` missing lid fasteners & LCD bezel.
- [ ] Optionally run `git status` and check repo size (`du -sh .git`) — target **`< 25 MB`** (without `kicad_packages3d/` or `ASSEMBLY.step`).
- [ ] Push to GitHub only when ready, add GitHub **Topics** (`atmega16`, `avr`, `kicad`, `pcb-design`, `embedded-c`, `development-board`, `openscad`, `educational-hardware`), and cut release **`v1.0.0-design`** (*"Design Complete — Pre-Prototype"*).
