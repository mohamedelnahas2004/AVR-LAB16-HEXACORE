# Hardware Architecture — AVR-LAB16 HEXACORE Rev 1.0

## 1. Design Philosophy

**AVR-LAB16 HEXACORE** is an original, two-layer (`F.Cu` + `B.Cu`), university-grade **ATmega16A-PU** educational development board built on a **140 × 100 mm chamfered octagonal-corner FR-4 deck** (`9 mm` corner chamfers, 4× M3 mounting holes). Every peripheral is isolated via jumpers or DIP switches so students can experiment with bare pins, ISP/JTAG, buses, and analog sensors without hardware conflicts.

## 2. Functional Blocks

1. **Power Management (`J1`, `J2`, `D2`, `F1`, `U2`, `SW2`, `C7–C10`, `R4`, `D3`):**
   - Dual-source input: 7–12 V DC center-positive barrel jack (`J1`, reverse-polarity protected by `1N5819` Schottky `D2`) or 5 V USB-C (`J2`, `5.1 kΩ` CC1/CC2 UFP pull-downs `R2`/`R3`, `500 mA` PTC polyfuse `F1`).
   - Regulated `REG_5V` via `L7805CV` (`U2`) with `100 µF` + `100 nF` input/output decoupling.
   - Manual SPDT break-before-make selector `SW2` (`PWR_SEL`) feeds `+5V` with **zero backfeed** between USB and barrel jack.
   - Test points `TP1` (`+5V`), `TP2` (`AVCC`), `TP3` (`AREF`), `TP4` (`GND`).
2. **MCU Core (`U1`, `Y1`, `C1–C6`, `L1`, `R1`, `D1`, `SW1`):**
   - Socketed `ATMEGA16A-PU` (`PDIP-40`) running at `16.000 MHz` (`HC-49/U` crystal `Y1`, `22 pF` C0G load caps `C1`/`C2`).
   - Analog supply `AVCC` filtered through `10 µH` axial choke `L1` + `100 nF` cap `C4`; `AREF` decoupled by `C5` (`100 nF`).
   - Reset network: `10 kΩ` pull-up (`R1`), `1N4148` ESD clamp diode (`D1`), tactile button `SW1`, optional `C6` noise filter (leave DNP when `JP2` DTR auto-reset is fitted).
3. **USB-to-UART Bridge (`J2`, `U3`, `C11–C13`, `JP1`, `JP2`, `R5/D4`, `R6/D5`):**
   - `CH340C` (crystal-less SOP-16) connected to `PD0` (`RXD`) and `PD1` (`TXD`) via isolation jumper `JP1`.
   - Active-LOW amber TX (`D4`) and blue RX (`D5`) activity indicators.
   - Optional DTR auto-reset coupling (`C13` 100 nF → `JP2` → `nRESET`).
4. **Programming & Debug (`J3`, `J4`):**
   - Standard Atmel 6-pin ISP header `J3` (`PB5–PB7`, `nRESET`, `+5V`, `GND`).
   - Standard Atmel 10-pin JTAG IDC header `J4` (`PC2–PC5`, `nRESET`, `+5V`, `GND`).
5. **Human Interface (`SW3`, `R9–R16`, `D6–D13`, `SW4–SW6`, `R17–R18`, `C15–C16`, `J9`, `RV2`, `R21`, `LS1`, `Q1`, `R19–R20`, `JP4`):**
   - 8 user LEDs (`D6–D13`) on `PB0–PB7`, isolated via 8-position DIP switch `SW3`.
   - 3 tactile pushbuttons: `SW4` (`PD2/INT0`, RC debounce), `SW5` (`PD3/INT1`, RC debounce), `SW6` (`PB2/INT2`, internal pull-up).
   - 16×2 HD44780 LCD socket `J9` (4-bit write-only on `PC2–PC7`, `RW=GND`, `RV2` contrast trimmer, `R21` 220 Ω backlight resistor).
   - Passive 5 V piezo buzzer `LS1` driven by `2N3904` NPN (`Q1`) from `PD7/OC2` via `JP4`.
6. **Analog, Memory & Expansion (`RV1`, `JP5`, `U5`, `JP6`, `U4`, `C14`, `R7–R8`, `JP3`, `J5–J8`, `J10–J13`):**
   - `RV1` 10 kΩ trimmer on `PA0/ADC0` (`JP5`); `LM35DZ` temperature sensor on `PA1/ADC1` (`JP6`).
   - `AT24C32` 4 KB I2C EEPROM (`0x50`) on `PC0/PC1` with switchable `4.7 kΩ` pull-ups (`JP3`).
   - External headers: `J5` (I2C), `J6` (SPI), `J7` (`PWM1/OC1B`), `J8` (`PWM2/OC1A`), and full 10-pin `PORTA–PORTD` headers (`J10–J13`, each with `+5V` + `GND`).
