/**
 * @file    board_config.h
 * @brief   Centralized hardware configuration for AVR-LAB16 HEXACORE Rev 1.0
 *
 * MCU:   ATmega16A-PU (PDIP-40)
 * Clock: 16.000 MHz external HC-49/U quartz crystal (Y1, C1=C2=22pF)
 *
 * All pin mappings are verified directly against KiCad schematic
 * AVR_LAB16_HEXACORE.kicad_sch and exported netlist.
 */
#ifndef HEXACORE_BOARD_CONFIG_H
#define HEXACORE_BOARD_CONFIG_H

#ifndef F_CPU
#define F_CPU 16000000UL
#endif

#include <avr/io.h>

/* ---- User LEDs D6..D13 (active-HIGH, isolated via DIP switch SW3) ---- */
#define HC_LED_DDR          DDRB
#define HC_LED_PORT         PORTB
#define HC_LED_PIN          PINB
#define HC_LED_MASK         0xFFU
#define HC_LED0_BIT         PB0
#define HC_LED1_BIT         PB1
#define HC_LED2_BIT         PB2  /* Shared with SW6 (BTN3_INT2) via SW3.3 */
#define HC_LED3_BIT         PB3  /* Shared with OC0 */
#define HC_LED4_BIT         PB4  /* Shared with SPI SS */
#define HC_LED5_BIT         PB5  /* Shared with ISP/SPI MOSI */
#define HC_LED6_BIT         PB6  /* Shared with ISP/SPI MISO */
#define HC_LED7_BIT         PB7  /* Shared with ISP/SPI SCK */

/* ---- Push Buttons (active-LOW) ---- */
#define HC_BTN1_DDR         DDRD
#define HC_BTN1_PORT        PORTD
#define HC_BTN1_PIN         PIND
#define HC_BTN1_BIT         PD2  /* SW4: INT0, ext 10k pull-up + 100nF RC */

#define HC_BTN2_DDR         DDRD
#define HC_BTN2_PORT        PORTD
#define HC_BTN2_PIN         PIND
#define HC_BTN2_BIT         PD3  /* SW5: INT1, ext 10k pull-up + 100nF RC */

#define HC_BTN3_DDR         DDRB
#define HC_BTN3_PORT        PORTB
#define HC_BTN3_PIN         PINB
#define HC_BTN3_BIT         PB2  /* SW6: INT2, NO ext pull-up -> enable internal pull-up! */

/* ---- 16x2 HD44780 LCD (J9, 4-bit write-only; RW tied to GND!) ----
 * IMPORTANT: Requires JTAGEN fuse disabled (HFUSE=0xD9) to free PC2..PC5. */
#define HC_LCD_DDR          DDRC
#define HC_LCD_PORT         PORTC
#define HC_LCD_RS_BIT       PC2  /* Shared with JTAG TCK */
#define HC_LCD_E_BIT        PC3  /* Shared with JTAG TMS */
#define HC_LCD_D4_BIT       PC4  /* Shared with JTAG TDO */
#define HC_LCD_D5_BIT       PC5  /* Shared with JTAG TDI */
#define HC_LCD_D6_BIT       PC6
#define HC_LCD_D7_BIT       PC7
#define HC_LCD_DATA_MASK    ((1U << HC_LCD_D4_BIT) | (1U << HC_LCD_D5_BIT) | \
                             (1U << HC_LCD_D6_BIT) | (1U << HC_LCD_D7_BIT))
#define HC_LCD_ALL_MASK     ((1U << HC_LCD_RS_BIT) | (1U << HC_LCD_E_BIT) | \
                             HC_LCD_DATA_MASK)

/* ---- TWI / I2C Bus (U4 AT24C32 @ 0x50, J5 external header) ---- */
#define HC_I2C_DDR          DDRC
#define HC_I2C_PORT         PORTC
#define HC_I2C_SCL_BIT      PC0  /* 4.7k pull-up via JP3.1-2 */
#define HC_I2C_SDA_BIT      PC1  /* 4.7k pull-up via JP3.3-4 */
#define HC_AT24C32_ADDR     0x50U /* A2=A1=A0=0 (grounded) */

/* ---- USART (U3 CH340C USB-UART via JP1) ---- */
#define HC_UART_DDR         DDRD
#define HC_UART_PORT        PORTD
#define HC_UART_RXD_BIT     PD0
#define HC_UART_TXD_BIT     PD1
#define HC_UART_DEFAULT_BAUD 9600UL

/* ---- SPI Bus (J6 header, ISP J3) ---- */
#define HC_SPI_DDR          DDRB
#define HC_SPI_PORT         PORTB
#define HC_SPI_SS_BIT       PB4
#define HC_SPI_MOSI_BIT     PB5
#define HC_SPI_MISO_BIT     PB6
#define HC_SPI_SCK_BIT      PB7

/* ---- PWM / Servo Headers ---- */
#define HC_PWM1_DDR         DDRD
#define HC_PWM1_BIT         PD4  /* J7: OC1B */
#define HC_PWM2_DDR         DDRD
#define HC_PWM2_BIT         PD5  /* J8: OC1A */

/* ---- Passive Piezo Buzzer (LS1 via Q1 2N3904 & JP4) ---- */
#define HC_BUZZER_DDR       DDRD
#define HC_BUZZER_PORT      PORTD
#define HC_BUZZER_BIT       PD7  /* OC2 */

/* ---- Analog Inputs (AVCC filtered via L1=10uH, C4=100nF; AREF C5=100nF) ---- */
#define HC_ADC_POT_CH       0U   /* PA0 via JP5 (RV1 10k trimmer) */
#define HC_ADC_LM35_CH      1U   /* PA1 via JP6 (U5 LM35DZ, 10 mV/C) */

#endif /* HEXACORE_BOARD_CONFIG_H */
