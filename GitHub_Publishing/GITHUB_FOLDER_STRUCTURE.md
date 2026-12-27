# AVR-LAB16 HEXACORE — Final Proposed GitHub Repository Structure

**Design Goals:** Clean separation of **Mechanical**, **Electrical**, **PCB Manufacturing**, **Firmware**, **Documentation**, **Engineering Reports**, and **Project Images**, minimal nesting, zero duplicate archives, and standard international hardware-repo readability.

> **Important:** Names marked *(existing)* already exist verbatim in the live workspace (`/home/antigravity/AVR_LAB16_HEXACORE/`). Names marked *(rename recommended)* or *(missing — to be added)* are **proposed targets** and are NOT claimed to exist yet. Keep original filenames until you are ready to reorganize (do not break internal relative references in `scripts/` or docs without updating them simultaneously).

```text
AVR-LAB16-HEXACORE/
│
├── README.md                                   # Upgraded root GitHub README (from GitHub_Publishing/README.md)
├── .gitignore                                  # Excludes .kicad_prl, build *.o/*.elf/*.map, backups, OS/IDE junk
├── LICENSE                                     # [MISSING — user to choose: CERN-OHL-P + MIT recommended]
│
├── Hardware/                                   # Electrical & PCB Source Design (KiCad 7.0.11)
│   ├── KiCad_Project/                          # (maps from current KiCad_Project/)
│   │   ├── AVR_LAB16_HEXACORE.kicad_pro        # [existing] Project config & netclasses
│   │   ├── AVR_LAB16_HEXACORE.kicad_sch        # [existing] Master schematic (95 entries, 97 nets)
│   │   └── AVR_LAB16_HEXACORE.kicad_pcb        # [existing] Routed 2-layer PCB (140 × 100 mm)
│   └── 3D_Models/                              # (maps from current 3D_Models/)
│       ├── AVR_LAB16_HEXACORE_ASSEMBLY.step    # [existing, 18.15 MB — Git LFS or GitHub Release]
│       ├── 3D_Model_Inventory.md               # [existing — update stale VM note]
│       └── README_3D_MODELS.md                 # [missing] Explains ${KICAD6/7_3DMODEL_DIR} mapping
│           (kicad_packages3d/ omitted from Git — users use local KiCad library)
│
├── Manufacturing/                              # Ready-to-Order PCB Fabrication & Assembly Outputs
│   ├── AVR_LAB16_HEXACORE_Gerbers_Drill.zip    # [existing, 387 KB] Single fab upload archive
│   ├── Gerbers/                                # [existing] Individual Gerbers + job.gbrjob
│   │   ├── AVR_LAB16_HEXACORE-F_Cu.gtl
│   │   ├── AVR_LAB16_HEXACORE-B_Cu.gbl
│   │   ├── AVR_LAB16_HEXACORE-F_Mask.gts
│   │   ├── AVR_LAB16_HEXACORE-B_Mask.gbs
│   │   ├── AVR_LAB16_HEXACORE-F_Paste.gtp
│   │   ├── AVR_LAB16_HEXACORE-B_Paste.gbp
│   │   ├── AVR_LAB16_HEXACORE-F_Silkscreen.gto
│   │   ├── AVR_LAB16_HEXACORE-B_Silkscreen.gbo
│   │   ├── AVR_LAB16_HEXACORE-Edge_Cuts.gm1
│   │   └── AVR_LAB16_HEXACORE-job.gbrjob
│   ├── Drill/                                  # [existing] Excellon NC drill files
│   │   ├── AVR_LAB16_HEXACORE-PTH.drl
│   │   ├── AVR_LAB16_HEXACORE-NPTH.drl
│   │   ├── AVR_LAB16_HEXACORE-PTH-drl_map.gbr
│   │   └── AVR_LAB16_HEXACORE-NPTH-drl_map.gbr
│   ├── BOM/
│   │   └── AVR_LAB16_HEXACORE_BOM.csv          # [existing] Full BOM CSV (or alias BOM.csv)
│   └── Pick_and_Place/
│       └── AVR_LAB16_HEXACORE_Top_CPL.csv      # [existing] Top CPL (or alias Pick_and_Place.csv)
│
├── Mechanical/                                 # Enclosure CAD, STLs, Coordinates & Drawings
│   ├── AVR_LAB16_HEXACORE_ENCLOSURE.scad       # [existing] Parametric OpenSCAD 2-piece enclosure
│   ├── AVR_LAB16_HEXACORE_ENCLOSURE_BOTTOM.stl # [existing] 1,260 triangles (ASCII STL)
│   ├── AVR_LAB16_HEXACORE_ENCLOSURE_TOP.stl    # [existing] 3,944 triangles (ASCII STL)
│   ├── AVR_LAB16_HEXACORE_ENCLOSURE_ASSEMBLY.stl # [existing] 5,124 triangles (ASCII STL)
│   ├── AVR_LAB16_HEXACORE_MECHANICAL_DIMENSIONS.pdf # [existing, 9 pages] PCB & height drawings
│   ├── AVR_LAB16_HEXACORE_ENCLOSURE_LAYOUT.pdf # [existing, 3 pages] Cutout & panel layout
│   ├── AVR_LAB16_HEXACORE_COMPONENT_COORDINATES.csv # [existing, 95 rows] X/Y/Rot/H table
│   ├── ENCLOSURE_3D_PREVIEW.png                # [existing] OpenSCAD CAD geometry preview
│   ├── Enclosure_Base.step                     # [MISSING] Solid STEP of bottom shell
│   ├── Enclosure_Cover.step                    # [MISSING] Solid STEP of top shell
│   ├── Enclosure_Assembly.step                 # [MISSING] Mated PCB + enclosure STEP assembly
│   ├── Mechanical_Assembly_Drawing.pdf         # [MISSING] Lid fasteners + LCD mounting + exploded view
│   └── Laser_Cut_Panels.dxf                    # [OPTIONAL / MISSING] If acrylic option added
│
├── Firmware/                                   # Embedded C (avr-gcc / avr-libc, zero Arduino)
│   ├── README.md                               # [existing]
│   ├── Makefile/
│   │   └── Makefile                            # [existing] GNU Make build & avrdude flash targets
│   ├── include/                                # [existing] board_config.h, hexacore_types.h + 11 headers
│   ├── drivers/                                # [existing] 11 register-level drivers (.c)
│   ├── applications/                           # [existing] 01_gpio_test .. 13_hexacore_demo (main.c)
│   └── build/                                  # Pre-compiled .hex kept (or move to GitHub Releases)
│       └── 01_gpio_test.hex .. 13_hexacore_demo.hex  # [existing, 13 Intel HEX files; *.o/*.elf/*.map ignored]
│
├── Documentation/                              # Technical Manuals, Schematic Exports & Visual Assets
│   ├── PROJECT_STATUS.md                       # [existing — update 3D model note]
│   ├── Hardware_Architecture.md                # [existing]
│   ├── MCU_Pin_Map.md                          # [existing]
│   ├── BOM.md                                  # [existing]
│   ├── Firmware_Guide.md                       # [existing]
│   ├── Programming_Guide.md                    # [existing]
│   ├── Troubleshooting.md                      # [existing]
│   ├── AVR_LAB16_HEXACORE_Schematic.pdf        # [existing] 1-page printable schematic PDF
│   ├── AVR_LAB16_HEXACORE.svg                  # [existing] Native vector schematic SVG (2.53 MB)
│   ├── GitHub_Assets/                          # [created] README-linked verified visuals & SVG diagrams
│   │   ├── hero_concept_powered_on.png
│   │   ├── pcb_3d_isometric.png
│   │   ├── pcb_top_view.png
│   │   ├── pcb_bottom_view.png
│   │   ├── enclosure_cad_preview.png
│   │   ├── enclosure_concept_render.png
│   │   ├── hardware_architecture.svg
│   │   ├── power_architecture.svg
│   │   └── firmware_architecture.svg
│   └── Datasheets/                             # [MISSING — optional links/PDFs, check redistribution rights]
│
├── Engineering_Reports/                        # Audits, Official Reports & Validation Evidence
│   ├── ERC/
│   │   ├── Schematic_Audit.md                  # [existing — fix HFUSE 0xD9 -> 0xC9 typo!]
│   │   └── baseline_netlist.net                # [existing] Official KiCad netlist export
│   ├── DRC/
│   │   └── DRC_Report.txt                      # [existing] Official pcbnew DRC report
│   ├── Footprint_Verification/
│   │   └── Footprint_Verification.md           # [existing] 37/37 unique footprints verified
│   ├── Firmware_Build/
│   │   └── Firmware_Build_Report.txt           # [existing] avr-gcc log + avr-size table
│   └── Hardware_Validation/
│       └── Hardware_Validation.md              # [existing] Summary & pre-order notes
│
├── 3D_Renders/                                 # Full-Resolution Inspection & Conceptual Renders
│   ├── 3D_Top_View.png                         # [existing, 2240×1600]
│   ├── 3D_Bottom_View.png                      # [existing, 2240×1600]
│   ├── 3D_Isometric_View.png                   # [existing, 2240×1520]
│   ├── HEXACORE_POWERED_ON_HERO.png            # [existing, 2560×1440, AI concept]
│   ├── HEXACORE_TECHNICAL_TOP.png              # [existing, 2560×1440, AI concept]
│   ├── HEXACORE_LAB_ENVIRONMENT.png            # [existing, 2560×1440, AI concept]
│   ├── HEXACORE_ENCLOSED_PRODUCT.png           # [existing, 2560×1440, AI concept]
│   └── VISUALIZATION_NOTES.md                  # [existing] Honesty & accuracy disclaimer
│
└── scripts/                                    # Reproducible Python Engineering Automation
    ├── fix_placement.py                        # [existing]
    ├── finalize_pcb.py                         # [existing]
    ├── render_pcb_views.py                     # [existing]
    ├── export_manufacturing.py                 # [existing]
    └── generate_mechanical_package.py          # [existing]
```

## Folder Descriptions & Notes

| Folder | Purpose | Notes on Current vs Target Layout |
|---|---|---|
| `KiCad_Project/` (or `Hardware/KiCad_Project/`) | Native editable schematic & PCB | Keeping `KiCad_Project/` at root avoids breaking relative links in existing docs/scripts unless you also update them. |
| `Manufacturing/` | Fab-ready PCB files | Keep both `AVR_LAB16_HEXACORE_Gerbers_Drill.zip` (quick upload) and unzipped `Gerbers/` + `Drill/` (Git diff inspection). |
| `Mechanical/` | Enclosure CAD, printable STLs & dimensioned PDFs | Add STEP solids + lid fasteners + LCD bezel/standoffs in next CAD revision. |
| `Firmware/` | Pure Embedded C + GNU Make | Keep `*.hex` in `build/` (68 KB total) or attach in GitHub Releases; exclude `*.o`, `*.elf`, `*.map`. |
| `Documentation/` | Manuals, schematic PDF/SVG, README assets | `GitHub_Assets/` is already populated with copied real renders + 3 verified SVG diagrams. |
| `Engineering_Reports/` | Audits, DRC, netlist, build log | Exclude `baseline_drc.txt` / `placed_drc.txt` unless keeping full layout-repair history. |
| `3D_Renders/` | Full-res source renders | Omit `baseline_placement.png`, `fixed_placement.png`, `baseline_pcb.svg`, and `*_official.svg` to trim ~5 MB if desired. |
| `scripts/` | Automation scripts | Retain all 5 scripts so anyone can reproduce exports, placement, and mechanical PDFs. |
