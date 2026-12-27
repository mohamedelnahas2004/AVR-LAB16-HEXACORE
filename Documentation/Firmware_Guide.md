# Firmware Development Guide — AVR-LAB16 HEXACORE

## 1. Layered Architecture

```
Application Layer  (applications/01..13/main.c)
        │
External Drivers   (lcd16x2, at24c32, lm35, buzzer)
        │
Core MCU Drivers   (gpio, timer, adc, uart, spi, twi, extint)
        │
Hardware Config    (include/board_config.h, include/hexacore_types.h)
        │
ATmega16A Hardware (16.000 MHz crystal, register-level avr-libc)
```

## 2. Design Principles

- **Zero Arduino dependency:** Pure Embedded C (`-std=gnu11 -Os -Wall -Wextra -Wshadow`).
- **Centralized pin definitions:** All port/bit assignments live exclusively in `Firmware/include/board_config.h`.
- **Safe interrupt practices:** Short ISRs, `volatile` flags/ring-buffer indices, `ATOMIC_BLOCK(ATOMIC_RESTORESTATE)` around multi-byte shared reads (`timer0_millis()`, `uart_available()`, `uart_read_byte()`).
- **No dynamic memory allocation:** Zero `malloc`/`free`, deterministic SRAM footprint.
- **Bus timeout safety:** `twi.c` enforces bounded polling timeouts to prevent lockups when `JP3` is open or a device is missing.
- **Hardware-aware drivers:**
  - `lcd16x2.c` uses delays rather than busy-flag polling because `J9.5` (`RW`) is tied to `GND`.
  - `extint.c` explicitly enables the internal pull-up on `PB2` (`SW6`/`INT2`) because it has no external pull-up resistor.
  - `timer.c` configures `Timer1` Mode 14 (`ICR1=39999`, prescaler `/8`) for exact `50 Hz` (`1–2 ms`) servo PWM on `J7`/`J8`.

## 3. Build & Memory Summary

All 13 applications compile cleanly with `avr-gcc` 7.3.0 (`0` warnings, `0` errors). See `Engineering_Reports/Firmware_Build/Firmware_Build_Report.txt` for the full build log and `avr-size` output.

- **ATmega16A Limits:** `16,384 B` Flash, `1,024 B` SRAM, `512 B` EEPROM.
- **Largest App (`13_hexacore_demo`):** `4,886 B` Flash (`29.8%`), `357 B` SRAM (`34.9%`).
