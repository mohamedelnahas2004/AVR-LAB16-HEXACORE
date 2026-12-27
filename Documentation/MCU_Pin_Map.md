# ATmega16A-PU Master Pin Map — AVR-LAB16 HEXACORE

**MCU:** `ATMEGA16A-PU` (PDIP-40, socketed `U1`)  
**Clock:** `16.000 MHz` (`Y1` + `C1`/`C2` 22 pF C0G)  
**Verified Against:** `KiCad_Project/AVR_LAB16_HEXACORE.kicad_sch` & exported netlist `Engineering_Reports/ERC/baseline_netlist.net`

| PDIP-40 Pin | AVR Pin | Alternate Functions | Connected On-Board Hardware | Isolation Jumper / Switch | Expansion Header |
|---:|---|---|---|---|---|
| 1 | `PB0` | `XCK` / `T0` | LED `D6` (`R9` 1k, active-HIGH) | `SW3.1` | `J11.3` |
| 2 | `PB1` | `T1` | LED `D7` (`R10` 1k, active-HIGH) | `SW3.2` | `J11.4` |
| 3 | `PB2` | `INT2` / `AIN0` | Button `SW6` (active-LOW, internal pull-up), LED `D8` (`R11` 1k) | `SW3.3` (LED) | `J11.5` |
| 4 | `PB3` | `OC0` / `AIN1` | LED `D9` (`R12` 1k, active-HIGH) | `SW3.4` | `J11.6` |
| 5 | `PB4` | `SS#` | SPI Header `J6.3`, LED `D10` (`R13` 1k) | `SW3.5` (LED) | `J11.7` |
| 6 | `PB5` | `MOSI` | ISP `J3.4`, SPI `J6.4`, LED `D11` (`R14` 1k) | `SW3.6` (LED) | `J11.8` |
| 7 | `PB6` | `MISO` | ISP `J3.1`, SPI `J6.5`, LED `D12` (`R15` 1k) | `SW3.7` (LED) | `J11.9` |
| 8 | `PB7` | `SCK` | ISP `J3.3`, SPI `J6.6`, LED `D13` (`R16` 1k) | `SW3.8` (LED) | `J11.10` |
| 9 | `RESET#` | Reset | `SW1`, `R1` 10k, `C6` 100nF (DNP for DTR), `D1` 1N4148, `J3.5`, `J4.6` | `JP2` (DTR) | — |
| 10 | `VCC` | +5V Supply | `+5V` rail, `C3` 100nF | `SW2` (PWR_SEL) | `J10–J13.1` |
| 11 | `GND` | Ground | `GND` plane | — | `J10–J13.2` |
| 12 | `XTAL2` | Crystal Out | `Y1.2` (16 MHz), `C2` 22pF | — | — |
| 13 | `XTAL1` | Crystal In | `Y1.1` (16 MHz), `C1` 22pF | — | — |
| 14 | `PD0` | `RXD` | `U3` CH340C TXD (`D4` amber TX LED) | `JP1.1–2` | `J13.3` |
| 15 | `PD1` | `TXD` | `U3` CH340C RXD (`D5` blue RX LED) | `JP1.3–4` | `J13.4` |
| 16 | `PD2` | `INT0` | Button `SW4` (`R17` 10k pull-up, `C15` 100nF, active-LOW) | — | `J13.5` |
| 17 | `PD3` | `INT1` | Button `SW5` (`R18` 10k pull-up, `C16` 100nF, active-LOW) | — | `J13.6` |
| 18 | `PD4` | `OC1B` | Servo/PWM1 Header `J7.3` (GND, +5V, SIG) | — | `J13.7` |
| 19 | `PD5` | `OC1A` | Servo/PWM2 Header `J8.3` (GND, +5V, SIG) | — | `J13.8` |
| 20 | `PD6` | `ICP1` | General GPIO / Timer1 Input Capture | — | `J13.9` |
| 21 | `PD7` | `OC2` | Piezo Buzzer `LS1` via `Q1` 2N3904 (`R19` 1k, `R20` 10k) | `JP4` | `J13.10` |
| 22 | `PC0` | `SCL` | `U4` AT24C32 (`0x50`), `J5.3`, `R7` 4.7k pull-up | `JP3.1–2` (PU) | `J12.3` |
| 23 | `PC1` | `SDA` | `U4` AT24C32 (`0x50`), `J5.4`, `R8` 4.7k pull-up | `JP3.3–4` (PU) | `J12.4` |
| 24 | `PC2` | `TCK` | LCD `J9.4` (`RS`), JTAG `J4.1` (`TCK`) | Disable `JTAGEN` | `J12.5` |
| 25 | `PC3` | `TMS` | LCD `J9.6` (`E`), JTAG `J4.5` (`TMS`) | Disable `JTAGEN` | `J12.6` |
| 26 | `PC4` | `TDO` | LCD `J9.11` (`D4`), JTAG `J4.3` (`TDO`) | Disable `JTAGEN` | `J12.7` |
| 27 | `PC5` | `TDI` | LCD `J9.12` (`D5`), JTAG `J4.9` (`TDI`) | Disable `JTAGEN` | `J12.8` |
| 28 | `PC6` | `TOSC1` | LCD `J9.13` (`D6`) | — | `J12.9` |
| 29 | `PC7` | `TOSC2` | LCD `J9.14` (`D7`) | — | `J12.10` |
| 30 | `AVCC` | Analog VCC | `+5V` via `L1` (10µH), `C4` (100nF), `RV1.1`, `U5.1`, `TP2` | — | — |
| 31 | `GND` | Analog GND | `GND` plane | — | — |
| 32 | `AREF` | Analog Ref | `C5` (100nF) to GND, `TP3` | — | — |
| 33–38 | `PA7–PA2` | `ADC7–ADC2` | Uncommitted Analog / Digital GPIO | — | `J10.10–5` |
| 39 | `PA1` | `ADC1` | `U5` LM35DZ (`10 mV/°C`, 0–100 °C → 0–1.0 V) | `JP6` (`TEMP_EN`) | `J10.4` |
| 40 | `PA0` | `ADC0` | `RV1` 10k Potentiometer (`0–AVCC`) | `JP5` (`POT_EN`) | `J10.3` |

## Connector Pinouts

- **`J3` (ISP 2×3):** `1:MISO(PB6)`, `2:+5V`, `3:SCK(PB7)`, `4:MOSI(PB5)`, `5:nRESET`, `6:GND`
- **`J4` (JTAG 2×5):** `1:TCK(PC2)`, `2:GND`, `3:TDO(PC4)`, `4:+5V`, `5:TMS(PC3)`, `6:nRESET`, `7:NC`, `8:NC`, `9:TDI(PC5)`, `10:GND`
- **`J5` (I2C 1×4):** `1:+5V`, `2:GND`, `3:SCL(PC0)`, `4:SDA(PC1)`
- **`J6` (SPI 1×6):** `1:+5V`, `2:GND`, `3:SS(PB4)`, `4:MOSI(PB5)`, `5:MISO(PB6)`, `6:SCK(PB7)`
- **`J7` (PWM1 1×3):** `1:GND`, `2:+5V`, `3:OC1B(PD4)`
- **`J8` (PWM2 1×3):** `1:GND`, `2:+5V`, `3:OC1A(PD5)`
- **`J9` (LCD 16×2 1×16):** `1:VSS(GND)`, `2:VDD(+5V)`, `3:V0(RV2)`, `4:RS(PC2)`, `5:RW(GND)`, `6:E(PC3)`, `7–10:NC`, `11:D4(PC4)`, `12:D5(PC5)`, `13:D6(PC6)`, `14:D7(PC7)`, `15:BL_A(+5V via R21 220Ω)`, `16:BL_K(GND)`
- **`J10–J13` (PORTA–D 1×10):** `1:+5V`, `2:GND`, `3..10:Px0..Px7`
