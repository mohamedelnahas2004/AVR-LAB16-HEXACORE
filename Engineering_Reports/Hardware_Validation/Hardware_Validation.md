# Hardware Validation & Manufacturing Readiness Report — AVR-LAB16 HEXACORE

**Revision:** 1.0  
**Validation Date:** 2026-12-27  
**Official DRC Report:** `Engineering_Reports/DRC/DRC_Report.txt` (`pcbnew.WriteDRCReport`, KiCad 7.0.11)  
**Firmware Build Report:** `Engineering_Reports/Firmware_Build/Firmware_Build_Report.txt` (`avr-gcc` 7.3.0)

## 1. Board Manufacturing Specifications

| Parameter | Value / Specification |
|---|---|
| Dimensions | `140.0 × 100.0 mm` (chamfered octagonal-corner deck, `9 mm` corners) |
| Layer Count | **2 copper layers** (`F.Cu` + `B.Cu`) |
| Substrate / Thickness | FR-4, `1.6 mm` nominal (assumed) |
| Copper Weight | `1 oz` / 35 µm (assumed) |
| Routed Segments | `1,185` (45° octilinear, FreeRouting 1.9.0 `-mt 0` + headless SES importer) |
| Vias | `62` total (`40` routing + `22` GND stitching vias) |
| Copper Zones | `2` filled solid `GND` pours (`F.Cu` and `B.Cu`, thermal reliefs `0.22 mm` gap / `0.30 mm` spoke) |
| Minimum Trace Width | `0.250 mm` (signals), `0.500 mm` (power nets) |
| Minimum Clearance | `0.200 mm` (signals), `0.220 mm` (power nets) |
| Minimum Via OD / Drill | `0.600 / 0.300 mm` (`0.150 mm` annular ring) |
| Minimum Pad Drill | `0.600 mm` |
| Edge Clearance | `0.55 mm` zone inset |
| Mounting Holes | `4× M3` NPTH (`3.2 mm` drill) at corners |

## 2. Official DRC Comparison (Baseline vs Final)

| DRC Category | Baseline (Recovered) | Final (Delivered) | Status |
|---|---:|---:|---|
| `unconnected_items` (pads) | `250` | **`0`** | PASS |
| `courtyards_overlap` | `26` | **`0`** | PASS |
| `solder_mask_bridge` | `14` | **`0`** | PASS |
| `clearance` | `8` | **`0`** | PASS |
| `hole_near_hole` | `7` | **`0`** | PASS |
| `silk_overlap` | `54` | **`0`** | PASS |
| `silk_over_copper` | `0` (`2` intermediate) | **`0`** | PASS |
| `text_height` | `0` (`1` intermediate) | **`0`** | PASS |
| Footprint errors | `0` | **`0`** | PASS |
| `starved_thermal` | `0` (no zones) | **`4`** | Reviewed* |
| `hole_clearance` | `4` | **`4`** | Reviewed** |

\* **`starved_thermal` (4 items):** `J8.1`, `D10.1`, `U4.2`, and `U4.7` each connect to one layer's `GND` pour with `1` thermal spoke (vs minimum `2` target) while **already electrically connected** to `GND` via routed tracks and/or the opposite layer's solid `GND` plane (`0` unconnected pads).  
\*\* **`hole_clearance` (4 items):** Official KiCad 7.0.11 `USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal` footprint has `0.1944 mm` NPTH locating-peg-to-pad spacing vs the board's `0.2500 mm` default rule. Within standard 2-layer fab capability (e.g., JLCPCB/PCBWay `≥ 0.15 mm` NPTH-to-copper). **Not suppressed.**

> **Note on `lib_footprint_issues`:** Reported when no global `fp-lib-table` is configured in the headless VM; all `37 / 37` unique footprints were independently verified present in `/usr/share/kicad/footprints/` (`Footprint_Verification.md`).

## 3. Verification Classification

| Layer | Method | Status |
|---|---|---|
| Schematic & Pin Parity | `kicad-cli sch export netlist` + automated parity audit (`97` nets, `0` mismatches) + datasheet check | **Verified (Software)** |
| Official `eeschema` GUI ERC | Not exposed by KiCad `7.0.11` headless CLI | **Not Run (CLI Limitation)** |
| PCB Design Rules | `pcbnew.WriteDRCReport()` (`0` unconnected, `0` shorts, `0` clearance/silk errors) | **Verified (Software)** |
| 3D Inspection | Dimensionally accurate Top/Bottom/Isometric geometric renders from live PCB geometry; `32` official `.wrl` refs preserved | **Geometric Inspection Complete** (install `kicad-packages3d` locally for full WRL mesh) |
| Firmware Compilation | `avr-gcc` 7.3.0 (`-Wall -Wextra -Wshadow -Os`), `13 / 13` apps built, `0` warnings/errors | **Verified (Build Only)** |
| Physical Hardware Testing | Power-up, ISP flashing, fuse programming, oscilloscope, UART/LCD/I2C/SPI/ADC bring-up | **NOT PERFORMED** (no physical board or programmer attached) |

## 4. Pre-Order Recommendations

1. Confirm fab house supports `0.19 mm` NPTH-to-copper clearance for `J2` (`USB4105`), or waive the 4 official-footprint `hole_clearance` items explicitly at order review.
2. Mark **`C6` DNP** (do not populate) on assembly builds where `JP2` (`DTR_RST` auto-reset) is used.
3. Verify `AVR_LAB16_HEXACORE_Gerbers_Drill.zip` visually in your fab's online Gerber viewer (JLCPCB/PCBWay/OSHPark) before placing a production order.
