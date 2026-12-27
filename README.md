# AVR-LAB16 HEXACORE

**Original Two-Layer ATmega16A-PU Educational Development Board — Hardware, PCB, Enclosure & Bare-Metal Embedded C Ecosystem (Rev 1.0)**

![AVR-LAB16 HEXACORE Conceptual Powered-On Visualization](Documentation/GitHub_Assets/hero_concept_powered_on.png)

> *Hero image note: Conceptual AI-generated powered-on visualization guided by the actual KiCad PCB layout and `13_hexacore_demo` display output format (illustrative values shown). **Not a photograph of a physically assembled or tested board**; minor micro-text artifacts exist on small silkscreen markings. For exact copper, silkscreen, and mechanical geometry, see the authoritative CAD views below and the native KiCad files.*

| Revision | MCU | Layers | Dimensions | Firmware | Verification Status |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `Rev 1.0` | `ATmega16A-PU` (PDIP-40, 16 MHz) | `2` (`F.Cu` + `B.Cu`) | `140.0 × 100.0 mm` | Pure Embedded C (`avr-gcc`, zero Arduino) | **Design & Build Complete — Not Physically Tested** |

---

## 1. Project Introduction

**AVR-LAB16 HEXACORE** is an original, university-grade **ATmega16A-PU** embedded systems laboratory board built on a distinctive chamfered octagonal-corner `140 × 100 mm` two-layer PCB. Unlike generic minimal breakout boards, every onboard peripheral is electrically isolated via **DIP switches or pin jumpers** so students and engineers can study bare-metal AVR peripherals, communication buses, ISP/JTAG debugging, analog sensing, and external prototyping without hardware conflicts.

## 2. Project Objectives

- Provide a self-contained, repairable (socketed PDIP-40 / DIP-8) educational platform for register-level AVR courses.
- Enforce clean two-layer (`F.Cu` + `B.Cu`) PCB design manufacturable by standard low-cost fabs.
- Supply a complete, warning-free bare-metal Embedded C driver library and progressive lab applications.
- Deliver reproducible manufacturing files, mechanical enclosure CAD, and transparent engineering validation reports.

## 3. Main Features

- **Microcontroller:** Socketed `ATmega16A-PU` (PDIP-40, 16 KB Flash, 1 KB SRAM, 512 B EEPROM) running at `16.000 MHz` (`HC-49/U` crystal).
- **Safe Dual Power:** `7–12 V DC` barrel jack (`1N5819` reverse-polarity + `L7805CV` 5 V regulator) **or** `5 V` USB Type-C (`5.1 kΩ` CC1/CC2 pull-downs + `500 mA` PTC polyfuse), selected via manual SPDT switch `SW2` (zero backfeed).
- **Onboard USB-to-UART:** Crystal-less `WCH CH340C` (SOIC-16) with TX/RX LEDs, `JP1` isolation, and optional `JP2` DTR auto-reset.
- **Human Interface:** 8× user LEDs (`PB0–PB7`) isolated via 8-position DIP switch `SW3`, 3× pushbuttons (`INT0`, `INT1` RC-debounced; `INT2` internal pull-up), passive 5 V piezo buzzer (`PD7/OC2` via `2N3904` + `JP4`), and 16×2 HD44780 LCD socket (`J9`, 4-bit write-only, `RV2` contrast trimmer).
- **Analog & Memory:** Filtered `AVCC` (`10 µH` inductor `L1` + `100 nF`), `10 kΩ` potentiometer (`RV1` → `PA0/ADC0` via `JP5`), `LM35DZ` temperature sensor (`PA1/ADC1` via `JP6`), and socketed `AT24C32` 4 KB I²C EEPROM (`0x50`, switchable `4.7 kΩ` pull-ups `JP3`).
- **Debug & Expansion:** Standard 6-pin Atmel ISP (`J3`), 10-pin JTAG IDC (`J4`), I²C (`J5`), SPI (`J6`), 2× PWM/Servo headers (`J7/J8`), and full 10-pin `PORTA–PORTD` headers (`J10–J13`, each with `+5V` and `GND`).

## 4. System Architecture

![AVR-LAB16 HEXACORE Hardware Architecture Block Diagram](Documentation/GitHub_Assets/hardware_architecture.svg)

See [Hardware_Architecture.md](Documentation/Hardware_Architecture.md) and [MCU_Pin_Map.md](Documentation/MCU_Pin_Map.md) for the complete pin-by-pin matrix and jumper settings.

## 5. Electrical Design Overview

### Power Distribution & Protection

![AVR-LAB16 HEXACORE Power Architecture Diagram](Documentation/GitHub_Assets/power_architecture.svg)

### Schematic Export

- **Vector Schematic (SVG):** [Documentation/AVR_LAB16_HEXACORE.svg](Documentation/AVR_LAB16_HEXACORE.svg)
- **Printable Schematic (PDF):** [Documentation/AVR_LAB16_HEXACORE_Schematic.pdf](Documentation/AVR_LAB16_HEXACORE_Schematic.pdf)
- **Audit & Netlist:** [Engineering_Reports/ERC/Schematic_Audit.md](Engineering_Reports/ERC/Schematic_Audit.md) | [baseline_netlist.net](Engineering_Reports/ERC/baseline_netlist.net)

### Critical Electrical Notes

- **JTAG vs LCD (`PC2–PC5`):** Factory ATmega16A ships with `JTAGEN=0` (enabled). Disable JTAG (`HFUSE=0xC9`) before using the 16×2 LCD on `J9`; remove the LCD when using JTAG (`J4`).
- **DTR Auto-Reset (`C6` DNP):** Leave `C6` (`100 nF`) **unpopulated (DNP)** when `JP2` is closed, otherwise `C6` + `C13` form a 1:1 divider that may miss the `≤ 0.2×VCC` reset threshold.
- **`L7805CV` Thermal Limit:** At `12 V DC` input and `500 mA`, `U2` dissipates `3.5 W`. Use `7–9 V DC` or a clip-on TO-220 heatsink above `200 mA`.

## 6. PCB Layout & 3D Views

Exact geometric renders generated directly from [KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb](KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb) (`1,185` octilinear segments, `40` routing vias + `22` `GND` stitching vias, solid `F.Cu` and `B.Cu` `GND` pours):

| 3D Isometric Geometric View | Top Copper & Silkscreen (`F.Cu`) | Bottom Copper & Silkscreen (`B.Cu`, mirrored) |
| :---: | :---: | :---: |
| ![3D Isometric PCB View](Documentation/GitHub_Assets/pcb_3d_isometric.png) | ![PCB Top View](Documentation/GitHub_Assets/pcb_top_view.png) | ![PCB Bottom View](Documentation/GitHub_Assets/pcb_bottom_view.png) |

## 7. Mechanical Design & Enclosure Overview

An initial parametric 2-piece protective enclosure exists in [Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE.scad](Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE.scad) with printable STLs and dimensioned drawings derived from the live KiCad `Edge.Cuts` and 3D model bounding boxes.

| Parameter | Value | Source / Verification |
| :--- | :---: | :--- |
| **PCB Envelope** | `140.0 × 100.0 × 1.6 mm` (`9 mm` chamfers) | Verified from KiCad `Edge.Cuts` |
| **Mounting Holes** | `4× M3` NPTH (`Ø3.2 mm`) at `(10.5, 10.5)` .. `(129.5, 89.5)` | Verified from KiCad footprints |
| **Enclosure Outer Size** | `149.0 × 109.0 × 36.6 mm` (`2.5 mm` wall) | Draft OpenSCAD (`ENCLOSURE.scad`) |
| **Internal Clearances** | `2.0 mm` perimeter gap, `5.0 mm` standoffs, `25.0 mm` above PCB | Draft OpenSCAD — verify real `100 µF` caps & LCD |
| **Tallest Verified CAD Part** | `U2` (`L7805CV`): `18.77 mm` (`Y1` crystal: `13.10 mm`) | Official KiCad 7.0.11 `.wrl` (`RV1`/`RV2` = `UNKNOWN`) |

| Authoritative OpenSCAD Enclosure Preview | Conceptual Enclosed Product Render *(illustrative)* |
| :---: | :---: |
| ![OpenSCAD Enclosure CAD Preview](Documentation/GitHub_Assets/enclosure_cad_preview.png) | ![Conceptual Enclosed Render](Documentation/GitHub_Assets/enclosure_concept_render.png) |

> **Mechanical Honesty Note:** `ENCLOSURE.scad` is a **draft parametric shell** — it includes the 4× M3 PCB floor standoffs and all connector/switch/LED/vent cutouts, but does **not yet include** lid-to-base clamping screws (conceptually depicted on the right), an LCD mounting bezel/standoffs, or solid `.step` exports of the enclosure halves. Verify `RV1`/`RV2` trimmer height, `C7`/`C9` cap heights, and `J9` LCD fit physically before final printing.

**Mechanical Deliverables:** [ENCLOSURE.scad](Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE.scad) · [BOTTOM.stl](Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE_BOTTOM.stl) · [TOP.stl](Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE_TOP.stl) · [MECHANICAL_DIMENSIONS.pdf](Mechanical/AVR_LAB16_HEXACORE_MECHANICAL_DIMENSIONS.pdf) · [ENCLOSURE_LAYOUT.pdf](Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE_LAYOUT.pdf) · [COMPONENT_COORDINATES.csv](Mechanical/AVR_LAB16_HEXACORE_COMPONENT_COORDINATES.csv) · [3D_Model_Inventory.md](3D_Models/3D_Model_Inventory.md)

## 8. Firmware Architecture

![AVR-LAB16 HEXACORE Firmware Layered Architecture](Documentation/GitHub_Assets/firmware_architecture.svg)

- **Toolchain:** `avr-gcc 7.3.0`, `avr-libc`, GNU Make (`-mmcu=atmega16 -DF_CPU=16000000UL -Os -std=gnu11 -Wall -Wextra -Wshadow`).
- **Design rules:** Zero Arduino dependency, zero dynamic memory (`malloc`/`free`), centralized pins in [board_config.h](Firmware/include/board_config.h), `ATOMIC_BLOCK` on shared ISR data, timeout-safe TWI.
- **Full guide:** [Documentation/Firmware_Guide.md](Documentation/Firmware_Guide.md) | [Firmware/README.md](Firmware/README.md) | [Firmware_Build_Report.txt](Engineering_Reports/Firmware_Build/Firmware_Build_Report.txt)

## 9. Software Applications (All 13 Built — 0 Warnings / 0 Errors)

| Application | Focus | Flash (B / 16,384) | SRAM (B / 1,024) |
| :--- | :--- | ---: | ---: |
| `01_gpio_test` | Digital port I/O smoke test | 1,176 (`7.2%`) | 100 (`9.8%`) |
| `02_led_blink` | Timer/delay LED blink on `PB0–PB7` | 1,230 (`7.5%`) | 100 (`9.8%`) |
| `03_button_led` | Debounced pushbutton-to-LED control | 1,426 (`8.7%`) | 106 (`10.4%`) |
| `04_timer_interrupt` | Hardware Timer0/1 interrupt tick | 1,372 (`8.4%`) | 100 (`9.8%`) |
| `05_pwm_servo` | `50 Hz` Timer1 Mode 14 servo PWM (`J7`/`J8`) | 1,254 (`7.7%`) | 88 (`8.6%`) |
| `06_adc_monitor` | Potentiometer (`RV1`) & `LM35DZ` readout | 2,004 (`12.2%`) | 172 (`16.8%`) |
| `07_uart_echo` | Interrupt-driven UART ring-buffer echo | 1,458 (`8.9%`) | 154 (`15.0%`) |
| `08_spi_loopback` | SPI master loopback test (`J6`) | 1,518 (`9.3%`) | 210 (`20.5%`) |
| `09_i2c_eeprom` | `AT24C32` (`0x50`) read/write verification | 2,732 (`16.7%`) | 308 (`30.1%`) |
| `10_lcd_display` | 16×2 HD44780 4-bit display demo | 1,996 (`12.2%`) | 130 (`12.7%`) |
| `11_external_interrupts` | `INT0`, `INT1`, `INT2` ISR handling | 1,828 (`11.2%`) | 229 (`22.4%`) |
| `12_buzzer_melody` | Timer2 passive piezo tones (`LS1`) | 1,546 (`9.4%`) | 116 (`11.3%`) |
| **`13_hexacore_demo`** | **Integrated demo (LCD, LM35, RV1, EEPROM, Servo, LEDs, UART)** | **4,886 (`29.8%`)** | **357 (`34.9%`)** |

## 10. Main Components & Specifications

Full sourcing table and MPN details live in [Documentation/BOM.md](Documentation/BOM.md) and [AVR_LAB16_HEXACORE_BOM.csv](Manufacturing/BOM/AVR_LAB16_HEXACORE_BOM.csv) (`95` schematic entries: `87` electronic/mechanical parts + `4× M3` holes + `4×` test-point pads, plus `2×` IC sockets and `8×` jumper shunts).

| Subsystem | Key Parts |
| :--- | :--- |
| MCU & Clock | `ATMEGA16A-PU` (PDIP-40 + socket), `16.000 MHz` HC-49/U (`Y1`), `2× 22 pF` (`C1/C2`) |
| Power | `CUI PJ-102A` (`J1`), `1N5819` (`D2`), `L7805CV` (`U2`), `GCT USB4105-GF-A` (`J2`), `Bourns MF-NSMF050-2` (`F1`), `C&K OS102011MS2QN1` (`SW2`) |
| USB-UART & Memory | `WCH CH340C` (`U3`), `AT24C32` / `24LC32A-I/P` (`U4` + DIP-8 socket) |
| Sensors & UI | `TI LM35DZ/NOPB` (`U5`), `2× Bourns 3386P-1-103LF` (`RV1/RV2`), `CTS 206-8ST` (`SW3`), `CUI CMT-1203` (`LS1`), `2N3904` (`Q1`), `11×` 3 mm LEDs, `4×` tactile switches |

## 11. Assembly Instructions (Summary)

1. Solder the **7 SMD parts first** (`J2` USB-C, `U3` CH340C, `F1`, `C11–C13`, `R2–R3`); inspect for bridges.
2. Install low-profile THT resistors, diodes (`D1`, `D2`), axial inductor (`L1`), ceramic caps, IC sockets (`U1-SKT`, `U4-SKT`), tactile buttons, DIP switch `SW3`, LEDs, and headers.
3. **Leave `C6` unpopulated (DNP)** if you plan to use `JP2` DTR auto-reset.
4. Install `U2` (`L7805CV`), `J1` DC jack, `C7/C9` electrolytics, `LS1` passive buzzer, `RV1/RV2` trimmers, and `Y1` crystal.
5. Before inserting `U1`/`U4`/LCD, power up and verify `+5V` (`TP1`), `AVCC` (`TP2`), `AREF` (`TP3`) vs `GND` (`TP4`).

## 12. Build & Programming Instructions

```bash
# 1. Compile all 13 firmware applications
make -C Firmware -f Makefile/Makefile all

# 2. Read current fuses first (never write blindly!)
avrdude -p m16 -c usbasp -U lfuse:r:-:h -U hfuse:r:-:h

# 3. Set 16 MHz full-swing crystal + disable JTAG to free PC2-PC5 for LCD
avrdude -p m16 -c usbasp -B 10 -U lfuse:w:0x3f:m -U hfuse:w:0xc9:m

# 4. Flash & verify integrated demonstration
avrdude -p m16 -c usbasp -U flash:w:Firmware/build/13_hexacore_demo.hex:i
avrdude -p m16 -c usbasp -U flash:v:Firmware/build/13_hexacore_demo.hex:i
```

See [Documentation/Programming_Guide.md](Documentation/Programming_Guide.md) for full `J3` ISP wiring and fuse-bit breakdowns (`HFUSE=0xC9` for LCD, `0x89` for JTAG debug).

## 13. PCB Manufacturing Instructions

- Upload [Manufacturing/AVR_LAB16_HEXACORE_Gerbers_Drill.zip](Manufacturing/AVR_LAB16_HEXACORE_Gerbers_Drill.zip) to your fabricator (`140 × 100 mm`, 2-layer FR-4, `1.6 mm`, `1 oz` Cu, HASL).
- **Pre-order check:** Verify visually in the fab Gerber viewer and confirm the fab supports **`≥ 0.15 mm` NPTH-to-copper clearance** for `J2` (`USB4105` locating pegs measure `0.1944 mm` vs the board's `0.2500 mm` default rule).
- Use [AVR_LAB16_HEXACORE_BOM.csv](Manufacturing/BOM/AVR_LAB16_HEXACORE_BOM.csv) and [AVR_LAB16_HEXACORE_Top_CPL.csv](Manufacturing/Pick_and_Place/AVR_LAB16_HEXACORE_Top_CPL.csv) for assembly quotes.

## 14. Mechanical Manufacturing Instructions

1. Export/slice `Mechanical/AVR_LAB16_HEXACORE_ENCLOSURE_BOTTOM.stl` and `ENCLOSURE_TOP.stl` (recommended: **PETG**, `0.2 mm` layer height, `3–4` perimeters, `20–30%` infill).
2. Add lid-fastening hardware and confirm `16×2 LCD` mounting clearance physically **before** ordering a batch — see [MISSING_FILES_REPORT.md](GitHub_Publishing/MISSING_FILES_REPORT.md).

## 15. Testing & Validation Status

| Stage | Status | Evidence / Notes |
| :--- | :---: | :--- |
| **Designed** (Schematic, 2-layer PCB, Draft Enclosure) | **DONE** | KiCad 7.0.11 native files + `ENCLOSURE.scad` |
| **Software Inspected** (Netlist parity, Footprints, DRC) | **DONE** | `0` unconnected, `0` shorts, `37/37` footprints; `4` `hole_clearance` + `4` `starved_thermal` documented in [DRC_Report.txt](Engineering_Reports/DRC/DRC_Report.txt) |
| **Compiled** (All 13 Embedded C apps) | **DONE** | `avr-gcc 7.3.0`, `0` warnings/errors ([Firmware_Build_Report.txt](Engineering_Reports/Firmware_Build/Firmware_Build_Report.txt)) |
| **Official GUI `eeschema` ERC** | **NOT RUN** | KiCad 7.0.11 CLI lacks headless `sch erc` |
| **Simulated** (SPICE / Proteus / SimulIDE) | **NOT RUN** | Not performed |
| **Physically Assembled** | **NO** | No PCB fabricated or soldered yet |
| **Physically Tested** | **NO** | No hardware bring-up, scope, or ISP flash test performed |

## 16. Repository Structure

See [GitHub_Publishing/GITHUB_FOLDER_STRUCTURE.md](GitHub_Publishing/GITHUB_FOLDER_STRUCTURE.md) and [GitHub_Publishing/COMPLETE_PROJECT_AUDIT.md](GitHub_Publishing/COMPLETE_PROJECT_AUDIT.md) for the complete 219-file audit and upload checklist.

## 17. Known Limitations

- **Physical verification pending:** Do **not** treat this board as production-ready until a Rev 1.0 prototype is fabricated, assembled, and bench-tested.
- **`J2` USB-C NPTH clearance:** `0.1944 mm` on KiCad's official `USB4105` footprint vs `0.2500 mm` default rule (`4×` DRC error flags; not suppressed).
- **`starved_thermal` (4 single-spoke pads):** `J8.1`, `D10.1`, `U4.2`, `U4.7` (already electrically connected via tracks/opposite plane).
- **Enclosure v0.1 gaps:** No lid clamping screws/tabs yet, no LCD bezel/standoffs, no enclosure `.step` solids, and `RV1`/`RV2` CAD heights marked `UNKNOWN`.
- **Documentation fix applied in this package:** `Schematic_Audit.md` line 81 was corrected from `0xD9` to **`HFUSE=0xC9`** (matching `Programming_Guide.md` and `B.SilkS`).
- **`SW6` (`PB2/INT2`):** Relies on internal pull-up and shares `PB2` with `SW3.3`/`D8`.
- **Educational scope only:** Not certified for mains, automotive, medical, or industrial PLC deployment.

## 18. Future Improvements

1. Run official KiCad 7/8 GUI `eeschema` ERC and fix the `HFUSE` typo in `Schematic_Audit.md`.
2. Fabricate and bench-test 5× Rev 1.0 prototypes; publish real photos, scope captures, and bring-up logs.
3. Upgrade `ENCLOSURE.scad` (and native STEP/Fusion 360 models) with lid screw bosses, LCD mounting bezel, and verified `RV1/RV2`/`C7/C9` heights.
4. Add a GitHub Actions workflow compiling all 13 firmware apps on every push.
5. Consider a Rev 2.0 board adding ESD arrays on USB D+/D−, reverse-polarity P-MOSFET, or optional `ATmega32A-PU` drop-in profile.

## 19. License

Copyright © 2026 Mohamed AbdElaal

This project uses a separate license for each type of content:

| Content | Folders | License |
| :--- | :--- | :--- |
| Hardware & Mechanical | `KiCad_Project/`, `Manufacturing/`, `Mechanical/` | [CERN-OHL-P-2.0](LICENSES/CERN-OHL-P-2.0.txt) |
| Firmware & Scripts | `Firmware/`, `scripts/` | [MIT](LICENSES/MIT.txt) |
| Documentation & Images | `Documentation/`, `Engineering_Reports/`, `GitHub_Publishing/`, `README.md` | [CC-BY-4.0](LICENSES/CC-BY-4.0.txt) |

Third-party material (such as KiCad library symbols, footprints and 3D models, datasheets, and trademarks) remains under its original license and is not relicensed by this project.

This project is provided **as is**, without warranty of any kind. The hardware has **not** been physically built or tested.
