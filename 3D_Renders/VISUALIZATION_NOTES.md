# AVR-LAB16 HEXACORE — Powered-On Product Visualization Notes

## 1. Source of Truth

These three conceptual product visualizations were guided directly by the real KiCad project and firmware:

- `KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb` (`140 × 100 mm` chamfered emerald FR-4, exact component placement)
- `Firmware/applications/13_hexacore_demo/main.c` (LCD format & LED behavior)
- `Firmware/include/board_config.h` (verified pin assignments)
- `Documentation/BOM.md` (package types & component colors)
- Reference overlays passed to the visualizer: `3D_Renders/3D_Top_View.png` and a Python-generated PCB+LCD layout blueprint derived from live `pcbnew` coordinates.

## 2. Generated Deliverables

- `HEXACORE_POWERED_ON_HERO.png` (`2560 × 1440` PNG) — Cinematic 3/4 studio hero shot
- `HEXACORE_TECHNICAL_TOP.png` (`2560 × 1440` PNG) — Overhead technical catalog view
- `HEXACORE_LAB_ENVIRONMENT.png` (`2560 × 1440` PNG) — Embedded systems lab desk with laptop & USB-C connection

## 3. Powered-On State Depicted (Consistent with Firmware & Power Architecture)

- **Power source:** USB-C cable connected to `J2` (`USB_5V` selected via `SW2`). External DC barrel jack `J1` is **unplugged** (single power source only).
- **LCD 16×2 (`J9`, blue backlight):** Exact output format from `13_hexacore_demo/main.c` with **illustrative** sensor/counter values (not measured hardware readings):
  - Row 1: `T:24.8C B:1` (illustrative LM35 temperature + EEPROM boot count)
  - Row 2: `P:512 S:1500us` (illustrative RV1 10-bit ADC reading + Timer1 servo pulse width)
- **LEDs:** `D3` (green PWR) illuminated, `D4` (amber TX) subtle activity glow, user LED row `D6–D13` showing running indicator (`D10` lit).

## 4. Honesty & Visual Accuracy Disclaimer

- These images are **conceptual AI-generated photorealistic product visualizations** created from the verified KiCad layout reference — they are **not** photographs of a physically assembled board, nor are they proof of physical electrical testing.
- Blender, POV-Ray, and `kicad-packages3d` (5.7 GB) were not installed in this headless environment; therefore no `.blend` file was produced. Authoritative CAD geometry lives in `KiCad_Project/AVR_LAB16_HEXACORE.kicad_pcb` and the exact geometric inspection renders `3D_Top_View.png`, `3D_Bottom_View.png`, and `3D_Isometric_View.png`.
- Minor AI-synthesis micro-text/package quirks exist on very small silkscreen labels (e.g., slight spelling distortion on small refs like `D10–D13`/`PORTB`/`PORTD` or tiny IC markings). For exact silkscreen text, pinouts, and copper geometry, always refer to the native KiCad files and `3D_Top_View.png`.
