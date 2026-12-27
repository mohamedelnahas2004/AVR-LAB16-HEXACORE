# AVR-LAB16 HEXACORE — Embedded C Firmware Package

**Target MCU:** `ATMEGA16A-PU` (PDIP-40)  
**System Clock:** `16.000 MHz` external quartz crystal (`F_CPU = 16000000UL`)  
**Toolchain:** `avr-gcc` 7.3.0, `avr-libc`, GNU Make, `avrdude` (No Arduino framework)

## Directory Layout

- `include/` — Centralized `board_config.h`, `hexacore_types.h`, and all driver headers
- `drivers/` — Reusable register-level drivers (`gpio`, `timer`, `adc`, `uart`, `spi`, `twi`, `extint`, `lcd16x2`, `at24c32`, `lm35`, `buzzer`)
- `applications/` — 12 standalone lab examples + `13_hexacore_demo` integrated board demo
- `Makefile/Makefile` — GNU Make build system generating `.elf`, `.hex`, `.map`, and `avr-size` reports
- `build/` — Compiled artifacts (ELF, HEX, MAP, object files)

## Building All Firmware Targets

```bash
cd Firmware
make -f Makefile/Makefile all
```

## Flashing via AVR ISP (`J3`, e.g., USBasp)

```bash
make -f Makefile/Makefile flash APP=13_hexacore_demo PROG=usbasp
```

> **Note:** Disable `SW3.6..8` if LEDs interfere with ISP programming, and program `HFUSE=0xC9`, `LFUSE=0x3F` (or `0xFF`) for 16 MHz full-swing crystal + `PC2..PC5` LCD operation. See `../Documentation/Programming_Guide.md` for full fuse bit tables.

## Verified Applications

| App | Purpose | Hardware Required |
|---|---|---|
| `01_gpio_test` | Knight-rider LED sweep (`PB0..PB7`) | `SW3.1..8` ON |
| `02_led_blink` | 1 Hz blink on `LED0` (`PB0`) | `SW3.1` ON |
| `03_button_led` | `SW4/5/6` control `LED0/1/3` | `SW3.3` OFF (isolates `SW6`) |
| `04_timer_interrupt` | Timer0 1 ms CTC non-blocking blink | `SW3.1..2` ON |
| `05_pwm_servo` | Timer1 50 Hz servo (`J7/J8`) + Timer0 PWM (`PB3`) | Optional servos on `J7`/`J8` |
| `06_adc_monitor` | `RV1` (`PA0`) + `LM35DZ` (`PA1`) over UART + LED bar | `JP1`, `JP5`, `JP6` fitted |
| `07_uart_echo` | Interrupt RX ring-buffer echo @ `115200 8N1` | `JP1` fitted, USB-C |
| `08_spi_loopback` | SPI master loopback on `J6` | Jumper `J6.4`↔`J6.5`, `SW3.5..8` OFF |
| `09_i2c_eeprom` | I2C bus scan + `AT24C32` R/W test (`0x50`) | `JP1`, `JP3` fitted |
| `10_lcd_display` | 16×2 HD44780 4-bit write-only demo | `J9` LCD fitted, `HFUSE=0xC9` |
| `11_external_interrupts` | `INT0` (`SW4`), `INT1` (`SW5`), `INT2` (`SW6`) | `JP1` fitted, `SW3.3` OFF |
| `12_buzzer_melody` | Musical scale on passive piezo `LS1` (`PD7/OC2`) | `JP4` fitted |
| `13_hexacore_demo` | Integrated demo of all on-board peripherals | `JP1,3,4,5,6`, LCD, `HFUSE=0xC9` |
