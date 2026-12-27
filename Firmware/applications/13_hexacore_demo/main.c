/**
 * 13_hexacore_demo — Integrated AVR-LAB16 HEXACORE Board Demonstration
 *
 * Exercises ALL on-board peripherals together cleanly within ATmega16A limits:
 *   - 16x2 LCD (J9, PC2..PC7; requires HFUSE=0xD9 / JTAGEN disabled)
 *   - LM35DZ Temp Sensor (PA1/ADC1 via JP6) & RV1 Potentiometer (PA0/ADC0 via JP5)
 *   - AT24C32 I2C EEPROM (U4 @ 0x50, PC0/PC1 via JP3) — boot counter
 *   - CH340C USB-UART (9600 8N1 via JP1) — live telemetry + commands ('b'=beep, 'r'=reset cnt)
 *   - Passive Piezo Buzzer (LS1, PD7/OC2 via JP4)
 *   - Timer0 1 ms tick & Timer1 50 Hz Servo PWM (J7/J8 controlled by RV1!)
 *   - Buttons SW4 (INT0: beep/mode), SW5 (INT1: save temp peak), SW6 (INT2: toggle LEDs)
 *   - LEDs D6..D13 (PB0..PB7 via SW3; keep SW3.3 OFF if using SW6)
 */
#include "board_config.h"
#include "gpio.h"
#include "timer.h"
#include "adc.h"
#include "uart.h"
#include "twi.h"
#include "at24c32.h"
#include "lcd16x2.h"
#include "lm35.h"
#include "buzzer.h"
#include "extint.h"
#include <avr/interrupt.h>
#include <util/atomic.h>

static volatile uint8_t g_flag_beep = 0;
static volatile uint8_t g_flag_save = 0;
static volatile uint8_t g_flag_mode = 0;

static void on_btn1(void) { g_flag_beep = 1; }
static void on_btn2(void) { g_flag_save = 1; }
static void on_btn3(void) { g_flag_mode = 1; }

int main(void) {
    /* Outputs (leave PB2 input+pull-up for SW6) */
    DDRB = (uint8_t)~(1U << HC_BTN3_BIT);
    PORTB = (1U << HC_BTN3_BIT);

    timer0_init_ctc_ms();
    timer1_init_pwm_50hz();
    uart_init(9600UL);
    twi_init(100000UL);
    lm35_init(); /* ADC with internal 2.56V ref, /128 prescaler */
    buzzer_init();
    lcd_init();

    extint0_init(EXTINT_FALLING, on_btn1);
    extint1_init(EXTINT_FALLING, on_btn2);
    extint2_init(EXTINT_FALLING, on_btn3);
    sei();

    /* Boot chime + EEPROM boot counter */
    uint8_t boots = 0;
    uint8_t ee_ok = (at24c32_read_byte(0x0000U, &boots) == HC_OK);
    if (ee_ok) {
        boots++;
        (void)at24c32_write_byte(0x0000U, boots);
    }

    lcd_set_cursor(0, 0);
    lcd_write_str("HEXACORE LAB16");
    lcd_set_cursor(1, 0);
    lcd_write_str("Boot #");
    lcd_write_int(ee_ok ? boots : 0);
    uart_write_str("\r\n=== AVR-LAB16 HEXACORE Integrated Demo ===\r\n");
    uart_write_str("Commands: b=beep, r=reset EEPROM boot count\r\n");
    buzzer_beep(880U, 80U);
    buzzer_beep(1320U, 80U);

    uint32_t last_upd = 0;
    uint8_t led_mode = 0;
    uint8_t led_step = 0;

    while (1) {
        /* Handle button flags */
        if (g_flag_beep) {
            ATOMIC_BLOCK(ATOMIC_RESTORESTATE) { g_flag_beep = 0; }
            buzzer_beep(1047U, 100U);
            uart_write_str("[BTN1/INT0] Beep\r\n");
        }
        if (g_flag_save) {
            ATOMIC_BLOCK(ATOMIC_RESTORESTATE) { g_flag_save = 0; }
            int16_t t = lm35_read_deci_c(2560U);
            (void)at24c32_write_byte(0x0001U, (uint8_t)(t / 10));
            buzzer_beep(1568U, 60U);
            uart_write_str("[BTN2/INT1] Saved T=");
            uart_write_int(t / 10);
            uart_write_str("C to EEPROM\r\n");
        }
        if (g_flag_mode) {
            ATOMIC_BLOCK(ATOMIC_RESTORESTATE) { g_flag_mode = 0; }
            led_mode ^= 1U;
            uart_write_str("[BTN3/INT2] LED mode toggled\r\n");
        }

        /* Handle UART commands */
        uint8_t cmd;
        if (uart_read_byte(&cmd) == HC_OK) {
            if (cmd == 'b') {
                buzzer_beep(988U, 120U);
            } else if (cmd == 'r') {
                boots = 0;
                (void)at24c32_write_byte(0x0000U, boots);
                uart_write_str("Boot count reset.\r\n");
            }
        }

        /* Periodic telemetry & display update every 500 ms */
        uint32_t now = timer0_millis();
        if ((now - last_upd) >= 500UL) {
            last_upd = now;

            uint16_t pot = adc_read_avg(HC_ADC_POT_CH, 4U);
            int16_t temp_dc = lm35_read_deci_c(2560U);
            uint16_t servo_us = (uint16_t)(1000U + ((uint32_t)pot * 1000UL) / 1023UL);
            timer1_set_oc1a_us(servo_us);
            timer1_set_oc1b_us((uint16_t)(3000U - servo_us));

            /* LED pattern (keep PB2 pulled up for SW6) */
            uint8_t pattern;
            if (led_mode == 0U) {
                pattern = (uint8_t)(1U << (led_step & 7U));
                led_step++;
            } else {
                uint8_t bars = (uint8_t)((pot * 9U) / 1024U);
                pattern = (bars == 0U) ? 0U : (uint8_t)((1U << bars) - 1U);
            }
            PORTB = (uint8_t)((pattern & ~(1U << HC_BTN3_BIT)) | (1U << HC_BTN3_BIT));

            /* Update LCD */
            lcd_set_cursor(0, 0);
            lcd_write_str("T:");
            lcd_write_int(temp_dc / 10);
            lcd_write_char('.');
            lcd_write_int(temp_dc % 10);
            lcd_write_str("C B:");
            lcd_write_int(boots);
            lcd_write_str("   ");

            lcd_set_cursor(1, 0);
            lcd_write_str("P:");
            lcd_write_int(pot);
            lcd_write_str(" S:");
            lcd_write_int(servo_us);
            lcd_write_str("us  ");

            /* UART telemetry */
            uart_write_str("T=");
            uart_write_int(temp_dc / 10);
            uart_write_byte('.');
            uart_write_int(temp_dc % 10);
            uart_write_str("C POT=");
            uart_write_uint(pot);
            uart_write_str(" SERVO=");
            uart_write_uint(servo_us);
            uart_write_str("us\r\n");
        }
    }
}
