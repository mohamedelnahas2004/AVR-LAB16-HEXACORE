# Programming & Fuse Configuration Guide — AVR-LAB16 HEXACORE

## 1. ISP Header Connection (`J3`, Standard Atmel 6-Pin)

| `J3` Pin | Signal | ATmega16A Pin | Notes |
|---:|---|---|---|
| 1 | `MISO` | `PB6` (pin 7) | Turn `SW3.7` OFF if programmer has weak drive |
| 2 | `+5V` | `VCC` (pin 10) | Match programmer target voltage (`5 V`) |
| 3 | `SCK` | `PB7` (pin 8) | Turn `SW3.8` OFF if needed |
| 4 | `MOSI` | `PB5` (pin 6) | Turn `SW3.6` OFF if needed |
| 5 | `nRESET` | `RESET#` (pin 9) | Leave `JP2` open during ISP if DTR interferes |
| 6 | `GND` | `GND` (pin 11/31) | Common ground |

## 2. Fuse Bit Configuration (CRITICAL — Read Before Writing!)

> **CAUTION:** Never guess or blindly write fuse bits! Setting `SPIEN=1` disables ISP programming permanently until high-voltage parallel programming is used. Always read current fuses first.

### Read Current Fuses
```bash
avrdude -p m16 -c usbasp -U lfuse:r:-:h -U hfuse:r:-:h
```

### Recommended Fuse Values for 16.000 MHz Crystal (`Y1`)

| Mode | `LFUSE` | `HFUSE` | Breakdown |
|---|---:|---:|---|
| **Factory Default** | `0xE1` | `0x99` | 1 MHz internal RC, `JTAGEN=0` (enabled!), `CKOPT=1` |
| **Normal Lab / LCD Mode (Recommended)** | `0x3F` | `0xC9` | **16 MHz ext crystal**, max startup `SUT=11`, **BOD 4.0 V enabled**, `CKOPT=0` (full rail-to-rail swing!), `SPIEN=0` (ISP enabled), **`JTAGEN=1` (disabled → frees `PC2–PC5` for LCD!)** |
| **Normal Lab / LCD Mode (No BOD)** | `0xFF` | `0xC9` | Same as above with `BODEN=1` (disabled) |
| **JTAG Debug Mode** | `0x3F` | `0x89` | 16 MHz full-swing crystal, `JTAGEN=0` (enabled on `PC2–PC5` — **remove LCD from `J9`!**) |

**Verify bit-by-bit (`HFUSE = 0xC9 = 1100_1001b`):**
- Bit 7 (`OCDEN`) = `1` (disabled)
- Bit 6 (`JTAGEN`) = `1` (disabled — frees `PC2..PC5` for 16×2 LCD)
- Bit 5 (`SPIEN`) = `0` (**enabled — ISP safe!**)
- Bit 4 (`CKOPT`) = `0` (full-swing crystal oscillator — **required for reliable 16 MHz on ATmega16A**)
- Bit 3 (`EESAVE`) = `1` (EEPROM cleared on chip erase)
- Bits 2..1 (`BOOTSZ1..0`) = `00` (1024 words)
- Bit 0 (`BOOTRST`) = `1` (reset vector `0x0000`)

### Write Fuses (LCD + 16 MHz Crystal)
```bash
avrdude -p m16 -c usbasp -B 10 -U lfuse:w:0x3f:m -U hfuse:w:0xc9:m
```
*(Use `-B 10` slow SCK clock the first time while a factory MCU is still at 1 MHz internal RC.)*

## 3. Flash & Verify Firmware

```bash
# Flash integrated demo
avrdude -p m16 -c usbasp -U flash:w:Firmware/build/13_hexacore_demo.hex:i

# Verify flash against HEX
avrdude -p m16 -c usbasp -U flash:v:Firmware/build/13_hexacore_demo.hex:i
```

## 4. Physical Testing Disclaimer

Firmware binaries in `Firmware/build/` were **compiled and size-verified** with `avr-gcc` 7.3.0. **Physical flashing and on-hardware verification have NOT been performed** in this environment because no physical AVR-LAB16 HEXACORE board or ISP programmer is attached.
