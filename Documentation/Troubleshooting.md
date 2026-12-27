# Troubleshooting Guide — AVR-LAB16 HEXACORE

| Symptom | Likely Cause | Fix |
|---|---|---|
| Board does not power on | `SW2` (`PWR_SEL`) set to wrong input | Switch `SW2` toward `USB_5V` (USB-C) or `REG_5V` (7–12 V barrel jack). Check `D3` green LED and `TP1` = +5 V. |
| LCD shows garbled text / blank blocks on `PC2–PC5` | `JTAGEN` fuse still enabled (`HFUSE=0x99`) | Set `HFUSE=0xC9` (`JTAGEN=1`) so `PC2–PC5` act as normal GPIO. Also adjust contrast trimmer `RV2`. |
| LCD backlight on, no characters | Contrast `RV2` misadjusted | Turn `RV2` slowly until dark boxes appear on row 1, then back off slightly. |
| `avrdude` fails to sync / wrong signature | Factory MCU running at 1 MHz RC while programmer SCK is too fast, or `SW3.6..8` loading ISP lines | Pass `-B 10` (slow SCK), switch `SW3.6..8` OFF, and ensure `JP2` is open during ISP. |
| DTR auto-reset fails over USB-UART (`JP2` fitted) | `C6` (100 nF) forms 1:1 divider with `C13` (100 nF) | Do **not** populate `C6` (DNP) or replace `C6` with ≤10 nF when using `JP2` auto-reset. |
| I2C EEPROM (`AT24C32`) returns NACK / timeout | `JP3` pull-up jumpers missing | Install both jumper shunts on `JP3` to enable 4.7 kΩ pull-ups on `PC0`/`PC1`. |
| UART shows gibberish characters | Wrong baud rate or MCU still on 1 MHz internal RC | Program `LFUSE=0x3F`, `HFUSE=0xC9` (`16 MHz` crystal) and match serial monitor (`9600` or `115200 8N1`, `JP1` fitted). |
| `SW6` (`BTN3/INT2`) reads stuck LOW or toggles `LED2` | `PB2` has no external pull-up, or `SW3.3` is ON | Enable internal pull-up in firmware (`PORTB |= (1<<PB2)`) and switch `SW3.3` OFF. |
| `L7805CV` (`U2`) gets hot | High input voltage (12 V) + high current load (LCD backlight + servo) | Use a 7–9 V DC supply or clip-on TO-220 heatsink; power high-current servos separately if needed. |
| Buzzer `LS1` is silent | `JP4` jumper not installed | Install shunt on `JP4` and confirm `buzzer_tone()` freq ≥ 100 Hz (piezo resonates best ~2–4 kHz). |
| LM35DZ reads noisy or 0 °C | `JP6` open or `AREF`/`AVCC` noisy | Fit `JP6` and ensure `C4`/`C5` are soldered; use 8-sample averaging (`lm35_read_deci_c`). |
