# Schematic Engineering Audit — AVR-LAB16 HEXACORE

**Source File:** `KiCad_Project/AVR_LAB16_HEXACORE.kicad_sch` (KiCad `20230121`)  
**Exported Netlist:** `Engineering_Reports/ERC/baseline_netlist.net` (`kicad-cli sch export netlist`)  
**Audit Date:** 2026-12-27

## 1. ERC Method & Transparency Note

KiCad `7.0.11` CLI does **not** include a headless `kicad-cli sch erc` subcommand (added in KiCad 8). Therefore, this audit combines:
1. **Official KiCad Netlist Export** (`kicad-cli sch export netlist --format kicadsexpr`).
2. **Automated Custom Netlist Verification** (single-pin nets, power/ground connectivity, `no_connect` validation, schematic-vs-PCB pin parity).
3. **Manual Engineering Review** of every IC, power rail, protection circuit, and peripheral against manufacturer datasheets.

This is **not** represented as an official GUI `eeschema` ERC report.

## 2. Structural Verification Summary

| Check | Result |
|---|---|
| Total placed symbol instances | `195` (`95` real components + `100` power/`PWR_FLAG` symbols) |
| Real components with footprints | `95 / 95` (`0` missing) |
| Footprints present in official KiCad 7.0.11 library | `37 / 37` unique footprints (`0` missing) |
| Total schematic nets | `97` (`81` active nets + `16` explicit `no_connect` nets) |
| Single-pin active (non-`no_connect`) nets | `0` |
| Schematic-to-PCB pad/net mismatches | `0` |
| Power symbols | `63× GND`, `33× +5V`, `4× PWR_FLAG` |

## 3. ATmega16A-PU (U1, PDIP-40) Pin Verification

All 40 pins of `U1` match the Microchip ATmega16A PDIP-40 datasheet:

| Pin | Function | Board Net | Notes |
|---:|---|---|---|
| 1–8 | PB0–PB7 | `PB0`–`PB7` | LEDs via `SW3` (`LED_EN`); `PB2`=`INT2` (`SW6`); `PB3`=`OC0`; `PB4..7`=SPI (`J6`); `PB5..7`=ISP (`J3`) |
| 9 | RESET# | `nRESET` | 10k pull-up (`R1`), 100nF (`C6`), 1N4148 clamp (`D1`), `SW1`, `JP2` DTR auto-reset, `J3.5`, `J4.6` |
| 10 | VCC | `+5V` | Decoupled by `C3` (100nF) |
| 11 | GND | `GND` | Direct return to ground plane |
| 12 | XTAL2 | `XTAL2` | `Y1` (16 MHz) + `C2` (22pF C0G) |
| 13 | XTAL1 | `XTAL1` | `Y1` (16 MHz) + `C1` (22pF C0G) |
| 14 | PD0 (RXD) | `PD0` | `CH340_TXD` via `JP1` (1–2), `J13.3` |
| 15 | PD1 (TXD) | `PD1` | `CH340_RXD` via `JP1` (3–4), `J13.4` |
| 16 | PD2 (INT0) | `PD2` | `SW4`, `R17` (10k pull-up), `C15` (100nF debounce), `J13.5` |
| 17 | PD3 (INT1) | `PD3` | `SW5`, `R18` (10k pull-up), `C16` (100nF debounce), `J13.6` |
| 18 | PD4 (OC1B) | `PD4` | `J7.3` (PWM1/Servo), `J13.7` |
| 19 | PD5 (OC1A) | `PD5` | `J8.3` (PWM2/Servo), `J13.8` |
| 20 | PD6 (ICP1) | `PD6` | `J13.9` |
| 21 | PD7 (OC2) | `PD7` | Buzzer control via `JP4` → `R19` → `Q1`, `J13.10` |
| 22 | PC0 (SCL) | `PC0` | `U4.6` (AT24C32), `J5.3`, 4.7k pull-up `R7` via `JP3` |
| 23 | PC1 (SDA) | `PC1` | `U4.5` (AT24C32), `J5.4`, 4.7k pull-up `R8` via `JP3` |
| 24 | PC2 (TCK) | `PC2` | `J9.4` (LCD `RS`), `J4.1` (JTAG `TCK`) — **requires `JTAGEN=1` (JTAG disabled, `HFUSE=0xC9`) to use LCD!** |
| 25 | PC3 (TMS) | `PC3` | `J9.6` (LCD `E`), `J4.5` (JTAG `TMS`) — **requires `JTAGEN=1` (JTAG disabled, `HFUSE=0xC9`)!** |
| 26 | PC4 (TDO) | `PC4` | `J9.11` (LCD `D4`), `J4.3` (JTAG `TDO`) — **requires `JTAGEN=1` (JTAG disabled, `HFUSE=0xC9`)!** |
| 27 | PC5 (TDI) | `PC5` | `J9.12` (LCD `D5`), `J4.9` (JTAG `TDI`) — **requires `JTAGEN=1` (JTAG disabled, `HFUSE=0xC9`)!** |
| 28 | PC6 | `PC6` | `J9.13` (LCD `D6`), `J12.9` |
| 29 | PC7 | `PC7` | `J9.14` (LCD `D7`), `J12.10` |
| 30 | AVCC | `AVCC` | Fed from `+5V` via `L1` (10µH), decoupled by `C4` (100nF), powers `RV1` & `U5` |
| 31 | GND | `GND` | Analog/digital return to ground plane |
| 32 | AREF | `AREF` | Decoupled by `C5` (100nF) to GND, `TP3` |
| 33–38 | PA7–PA2 | `PA7`–`PA2` | Brought out to `J10` (`PORTA` expansion) |
| 39 | PA1 (ADC1) | `PA1` | `U5` (LM35DZ) via `JP6` (`TEMP_EN`), `J10.4` |
| 40 | PA0 (ADC0) | `PA0` | `RV1` (10k pot) via `JP5` (`POT_EN`), `J10.3` |

## 4. Peripheral & Protection Circuit Audit

- **USB-C (`J2`):** `CC1`/`CC2` each have `5.1 kΩ` pull-downs (`R2`, `R3`) to GND (proper UFP/sink detection). `VBUS` goes through `500 mA` PTC polyfuse `F1` to `USB_5V`. `SBU1`/`SBU2` marked `no_connect`. Shield pads tied to `GND`.
- **DC Barrel Jack (`J1`):** Center-positive 7–12V input protected by `1N5819` Schottky reverse-polarity diode `D2` (`A`=`VIN_RAW`, `K`=`VIN_PROT`). Input bulk `C7` (100 µF) + bypass `C8` (100 nF).
- **5V Linear Regulator (`U2`, `L7805CV`):** `1=IN (VIN_PROT)`, `2=GND`, `3=OUT (REG_5V)`. Output bulk `C9` (100 µF) + bypass `C10` (100 nF).
- **Power Selector (`SW2`, SPDT):** Selects `USB_5V` (pin 1) or `REG_5V` (pin 3) onto `+5V` (pin 2). Prevents USB-to-barrel backfeed.
- **CH340C (`U3`, SOIC-16):** Pinout verified against WCH CH340C datasheet (no external crystal needed): `1=GND`, `2=TXD→JP1→PD0(RXD)`, `3=RXD←JP1←PD1(TXD)`, `4=V3` (`C12` 100nF), `5=UD+`, `6=UD-`, `13=DTR#→C13→JP2`, `16=VCC (+5V)` (`C11` 100nF). Unused control pins marked `no_connect`.
- **ISP (`J3`, 2×3) & JTAG (`J4`, 2×5):** Both match standard Atmel/Microchip pinouts (`J3`: 1=MISO, 2=VCC, 3=SCK, 4=MOSI, 5=RESET, 6=GND; `J4`: 1=TCK, 2=GND, 3=TDO, 4=VTref, 5=TMS, 6=nSRST, 7/8=NC, 9=TDI, 10=GND).
- **I2C & EEPROM (`U4`, `AT24C32`):** Address pins `A0..A2` and `WP` tied to `GND` (7-bit address `0x50`, writable). `4.7 kΩ` pull-ups (`R7`, `R8`) gated by `JP3`.
- **LCD 16×2 (`J9`):** Standard HD44780 16-pin, 4-bit interface on `PC2..PC7`. **`RW` (pin 5) is tied to `GND` (write-only mode)** — firmware must use delays rather than busy-flag reads. Backlight anode has `220 Ω` series resistor `R21`.
- **LEDs (`D3..D13`):** All oriented correctly (`1=K`, `2=A`). Power LED green (`D3`, active-HIGH), UART TX/RX amber/blue (`D4`/`D5`, active-LOW from CH340C), user LEDs `D6..D13` on `PB0..PB7` via `SW3` + `1 kΩ` (`R9..R16`, active-HIGH).
- **Buzzer (`LS1`, `Q1`):** Passive 5V piezo driven low-side by `2N3904` (`1=E/GND`, `2=B/Q1_B`, `3=C/BUZ_N`) via `JP4` + `R19` (1k base) + `R20` (10k pull-down).

## 5. Engineering Findings & Recommendations (No Unjustified Schematic Changes)

| Severity | Finding | Detail & Recommended Action |
|---|---|---|
| **Important** | **Reset Cap / DTR Auto-Reset Divider (`C6` vs `C13`)** | With `JP2` closed, `C13` (100nF) and `C6` (100nF) form a 1:1 capacitive divider during a DTR falling edge, pulling `nRESET` from 5V to only ~2.5V — potentially missing the ATmega16A reset threshold (`≤ 0.2×VCC = 1.0V`). **Recommendation:** Leave **`C6` DNP** (do not populate) or reduce to ≤10nF if using CH340C DTR auto-reset (`JP2` installed). Keep the footprint on PCB so users can populate `C6` if `JP2` is left open for noisy lab environments. |
| **Important** | **JTAG / LCD Pin Multiplexing (`PC2..PC5`)** | ATmega16A ships with `JTAGEN=0` (enabled), locking `PC2..PC5` for JTAG. **Action:** Disable `JTAGEN` in `HFUSE` (`0xC9` — `JTAGEN=1` disabled, `SPIEN=0` enabled, `CKOPT=0` full-swing crystal for 16 MHz) before using the 16×2 LCD (matching `Documentation/Programming_Guide.md` and `B.SilkS`). Never connect a JTAG probe and LCD simultaneously. |
| **Notice** | **`SW6` (`BTN3_INT2` on `PB2`) Pull-Up & Sharing** | Unlike `SW4`/`SW5` (which have 10k pull-ups + 100nF RC debounce), `SW6` relies on the internal AVR pull-up (`PORTB |= (1<<PB2)`) and shares `PB2` with `SW3.3`/`D8`. Firmware must enable the internal pull-up and debounce in software; disable `SW3.3` if pressing `SW6` while driving `PB2` high. |
| **Notice** | **Passive Piezo Bleed / Inductive Variant (`LS1`)** | No parallel bleed resistor or flyback diode across `LS1`. Acceptable for a capacitive passive piezo transducer (as specified); if substituting an *electromagnetic* passive buzzer, solder a `1N4148` flyback diode across `LS1` (cathode to `+5V`). |
| **Notice** | **L7805CV (`U2`) Thermal Dissipation** | At 12V DC input and 500 mA load, dissipation is `(12−5)×0.5 = 3.5 W`. Recommend 7–9V DC input or adding a clip-on TO-220 heatsink for loads >200 mA. PCB placement preserves clearance around `U2`. |
| **Notice** | **USB-C (`J2`) Official Footprint NPTH Clearance** | KiCad 7.0.11's `USB4105` footprint has `0.1944 mm` NPTH-to-pad clearance vs the board's `0.2500 mm` default rule (within JLCPCB/PCBWay 2-layer `≥0.15 mm` NPTH capability). |
