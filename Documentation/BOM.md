# Bill of Materials (BOM) — AVR-LAB16 HEXACORE

**Board Revision:** 1.0  
**Total Component Count:** 95 (91 electrical/mechanical parts + 4 M3 mounting holes; 4 test points are PCB pads)  
**Source:** Generated directly from `KiCad_Project/AVR_LAB16_HEXACORE.kicad_sch`

## Grouped BOM (Procurement View)

| Qty | References | Value | Footprint | Suggested MPN / Spec | Notes |
|---:|---|---|---|---|---|
| 2 | C1, C2 | `22pF` | `Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm` | Generic (see footprint & ratings) |  |
| 9 | C3, C4, C5, C6, C8, C10, C14, C15, C16 | `100nF` | `Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm` | Generic (see footprint & ratings) | Mark C6 **DNP** (or ≤10nF) when JP2 DTR auto-reset is fitted |
| 2 | C7, C9 | `100uF` | `Capacitor_THT:CP_Radial_D6.3mm_P2.50mm` | Generic (see footprint & ratings) |  |
| 3 | C11, C12, C13 | `100nF` | `Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder` | Generic (see footprint & ratings) |  |
| 1 | D1 | `1N4148` | `Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal` | Vishay 1N4148 (DO-35) |  |
| 1 | D2 | `1N5819` | `Diode_THT:D_DO-41_SOD81_P7.62mm_Horizontal` | Vishay 1N5819-E3/54 (DO-41) |  |
| 1 | D3 | `PWR_GRN` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D4 | `TX_AMB` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D5 | `RX_BLU` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D6 | `LED0` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D7 | `LED1` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D8 | `LED2` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D9 | `LED3` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D10 | `LED4` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D11 | `LED5` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D12 | `LED6` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | D13 | `LED7` | `LED_THT:LED_D3.0mm` | Generic (see footprint & ratings) |  |
| 1 | F1 | `500mA` | `Fuse:Fuse_1206_3216Metric_Pad1.42x1.75mm_HandSolder` | Bourns MF-NSMF050-2 (1206 PTC, 500mA hold) |  |
| 4 | H1, H2, H3, H4 | `M3` | `MountingHole:MountingHole_3.2mm_M3` | Generic (see footprint & ratings) | NPTH 3.2 mm hole (no component soldered) |
| 1 | J1 | `DC_7-12V` | `Connector_BarrelJack:BarrelJack_Horizontal` | CUI PJ-102A / 2.1×5.5mm Center-Pos Jack |  |
| 1 | J2 | `USB-C` | `Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal` | GCT USB4105-GF-A (16-pin USB 2.0 Type-C) |  |
| 1 | J3 | `ISP_6P` | `Connector_PinHeader_2.54mm:PinHeader_2x03_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | J4 | `JTAG_10P` | `Connector_IDC:IDC-Header_2x05_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | J5 | `I2C` | `Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | J6 | `SPI` | `Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | J7 | `PWM1_OC1B` | `Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | J8 | `PWM2_OC1A` | `Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | J9 | `LCD_16x2` | `Connector_PinSocket_2.54mm:PinSocket_1x16_P2.54mm_Vertical` | Generic (see footprint & ratings) | 1×16 female pin socket for removable HD44780 16×2 module |
| 1 | J10 | `PORTA` | `Connector_PinHeader_2.54mm:PinHeader_1x10_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | J11 | `PORTB` | `Connector_PinHeader_2.54mm:PinHeader_1x10_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | J12 | `PORTC` | `Connector_PinHeader_2.54mm:PinHeader_1x10_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | J13 | `PORTD` | `Connector_PinHeader_2.54mm:PinHeader_1x10_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | JP1 | `UART_EN` | `Connector_PinHeader_2.54mm:PinHeader_2x02_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | JP2 | `DTR_RST` | `Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | JP3 | `I2C_PU` | `Connector_PinHeader_2.54mm:PinHeader_2x02_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | JP4 | `BUZ_EN` | `Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | JP5 | `POT_EN` | `Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | JP6 | `TEMP_EN` | `Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical` | Generic (see footprint & ratings) |  |
| 1 | L1 | `10uH` | `Inductor_THT:L_Axial_L6.6mm_D2.7mm_P10.16mm_Horizontal_Vishay_IM-2` | Vishay IM-2 10µH Axial Inductor |  |
| 1 | LS1 | `BUZZER_5V` | `Buzzer_Beeper:Buzzer_12x9.5RM7.6` | CUI CMT-1203 / 12×9.5mm RM7.6 Passive Piezo |  |
| 1 | Q1 | `2N3904` | `Package_TO_SOT_THT:TO-92_Inline_Wide` | ON Semi 2N3904BU (TO-92, E-B-C) |  |
| 4 | R1, R17, R18, R20 | `10k` | `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal` | Generic (see footprint & ratings) |  |
| 2 | R2, R3 | `5.1k` | `Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder` | Generic (see footprint & ratings) |  |
| 12 | R4, R5, R6, R9, R10, R11, R12, R13, R14, R15, R16, R19 | `1k` | `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal` | Generic (see footprint & ratings) |  |
| 2 | R7, R8 | `4.7k` | `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal` | Generic (see footprint & ratings) |  |
| 1 | R21 | `220R` | `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal` | Generic (see footprint & ratings) |  |
| 1 | RV1 | `10k` | `Potentiometer_THT:Potentiometer_Bourns_3386P_Vertical` | Bourns 3386P-1-103LF (10k Trimmer) |  |
| 1 | RV2 | `10k_CONT` | `Potentiometer_THT:Potentiometer_Bourns_3386P_Vertical` | Bourns 3386P-1-103LF (10k Trimmer) |  |
| 1 | SW1 | `RESET` | `Button_Switch_THT:SW_PUSH_6mm` | Generic (see footprint & ratings) |  |
| 1 | SW2 | `PWR_SEL` | `Button_Switch_THT:SW_Slide_SPDT_Straight_CK_OS102011MS2Q` | C&K OS102011MS2QN1 (SPDT Slide Switch) |  |
| 1 | SW3 | `LED_EN` | `Button_Switch_THT:SW_DIP_SPSTx08_Slide_9.78x22.5mm_W7.62mm_P2.54mm` | CTS 206-8ST / 8-Pos DIP Switch (2.54mm) |  |
| 1 | SW4 | `BTN1_INT0` | `Button_Switch_THT:SW_PUSH_6mm` | Generic (see footprint & ratings) |  |
| 1 | SW5 | `BTN2_INT1` | `Button_Switch_THT:SW_PUSH_6mm` | Generic (see footprint & ratings) |  |
| 1 | SW6 | `BTN3_INT2` | `Button_Switch_THT:SW_PUSH_6mm` | Generic (see footprint & ratings) |  |
| 1 | TP1 | `TP_5V` | `TestPoint:TestPoint_THTPad_D1.5mm_Drill0.7mm` | Generic (see footprint & ratings) |  |
| 1 | TP2 | `TP_AVCC` | `TestPoint:TestPoint_THTPad_D1.5mm_Drill0.7mm` | Generic (see footprint & ratings) |  |
| 1 | TP3 | `TP_AREF` | `TestPoint:TestPoint_THTPad_D1.5mm_Drill0.7mm` | Generic (see footprint & ratings) |  |
| 1 | TP4 | `TP_GND` | `TestPoint:TestPoint_THTPad_D1.5mm_Drill0.7mm` | Generic (see footprint & ratings) |  |
| 1 | U1 | `ATMEGA16A-PU` | `Package_DIP:DIP-40_W15.24mm_Socket` | Microchip ATMEGA16A-PU (PDIP-40) | Mount in machined 40-pin DIP socket |
| 1 | U2 | `L7805CV` | `Package_TO_SOT_THT:TO-220-3_Vertical` | STMicroelectronics L7805CV (TO-220-3) | Add clip-on TO-220 heatsink for >200 mA @ 12V |
| 1 | U3 | `CH340C` | `Package_SO:SOIC-16_3.9x9.9mm_P1.27mm` | WCH CH340C (SOP-16) |  |
| 1 | U4 | `AT24C32` | `Package_DIP:DIP-8_W7.62mm_Socket` | Microchip AT24C32 / 24LC32A-I/P (DIP-8) | Mount in 8-pin DIP socket |
| 1 | U5 | `LM35DZ` | `Package_TO_SOT_THT:TO-92_Inline_Wide` | Texas Instruments LM35DZ/NOPB (TO-92) |  |
| 1 | Y1 | `16MHz` | `Crystal:Crystal_HC49-U_Vertical` | Abracon ABL-16.000MHZ-B2 (HC-49/U) |  |

## Itemized Assembly Notes
- **Passives:** All axial resistors `DIN0207` 1/4W 1%–5% carbon/metal film. `R2`, `R3` are `0805` SMD (hand-solder pads). `C1`/`C2` must be C0G/NP0 ±5% 22 pF. `C7` rated ≥25V; `C9` rated ≥16V.
- **USB-C & CH340C:** `J2`, `F1`, `R2`, `R3`, `C11`, `C12`, `C13`, `U3` are SMD with hand-solder-friendly pad extensions.
- **Connectors:** Add 2.54 mm jumper shunts for `JP1` (×2), `JP2` (×1, optional auto-reset), `JP3` (×2), `JP4` (×1), `JP5` (×1), `JP6` (×1).
- **Accessories (not soldered):** 16×2 HD44780 LCD module (with pin header), 4× M3 brass standoffs/screws.
