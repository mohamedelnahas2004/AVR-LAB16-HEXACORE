#include "lcd16x2.h"
#include "board_config.h"
#include <util/delay.h>

static void lcd_pulse_enable(void) {
    HC_LCD_PORT |= (1U << HC_LCD_E_BIT);
    _delay_us(2);
    HC_LCD_PORT &= (uint8_t)~(1U << HC_LCD_E_BIT);
    _delay_us(50);
}

static void lcd_write_nibble(uint8_t nib) {
    uint8_t port_val = (uint8_t)(HC_LCD_PORT & ~HC_LCD_DATA_MASK);
    if (nib & 0x01U) port_val |= (1U << HC_LCD_D4_BIT);
    if (nib & 0x02U) port_val |= (1U << HC_LCD_D5_BIT);
    if (nib & 0x04U) port_val |= (1U << HC_LCD_D6_BIT);
    if (nib & 0x08U) port_val |= (1U << HC_LCD_D7_BIT);
    HC_LCD_PORT = port_val;
    lcd_pulse_enable();
}

static void lcd_send(uint8_t val, uint8_t is_data) {
    if (is_data) {
        HC_LCD_PORT |= (1U << HC_LCD_RS_BIT);
    } else {
        HC_LCD_PORT &= (uint8_t)~(1U << HC_LCD_RS_BIT);
    }
    lcd_write_nibble((uint8_t)(val >> 4));
    lcd_write_nibble((uint8_t)(val & 0x0FU));
}

static void lcd_cmd(uint8_t cmd) {
    lcd_send(cmd, 0);
    if (cmd == 0x01U || cmd == 0x02U) {
        _delay_ms(2);
    }
}

void lcd_init(void) {
    HC_LCD_DDR |= HC_LCD_ALL_MASK;
    HC_LCD_PORT &= (uint8_t)~HC_LCD_ALL_MASK;
    _delay_ms(50);

    /* HD44780 4-bit initialization sequence */
    lcd_write_nibble(0x03U);
    _delay_ms(5);
    lcd_write_nibble(0x03U);
    _delay_us(150);
    lcd_write_nibble(0x03U);
    _delay_us(150);
    lcd_write_nibble(0x02U); /* 4-bit mode */

    lcd_cmd(0x28U); /* 4-bit, 2 lines, 5x8 font */
    lcd_cmd(0x08U); /* Display off */
    lcd_cmd(0x01U); /* Clear */
    lcd_cmd(0x06U); /* Entry mode: increment, no shift */
    lcd_cmd(0x0CU); /* Display on, cursor off, blink off */
}

void lcd_clear(void) { lcd_cmd(0x01U); }
void lcd_home(void)  { lcd_cmd(0x02U); }

void lcd_set_cursor(uint8_t row, uint8_t col) {
    static const uint8_t row_off[2] = { 0x00U, 0x40U };
    lcd_cmd((uint8_t)(0x80U | (row_off[row & 1U] + (col & 0x0FU))));
}

void lcd_write_char(char c) {
    lcd_send((uint8_t)c, 1);
}

void lcd_write_str(const char *s) {
    while (*s) {
        lcd_write_char(*s++);
    }
}

void lcd_write_int(int32_t v) {
    char buf[12];
    uint8_t i = 0;
    if (v < 0) {
        lcd_write_char('-');
        v = -v;
    }
    if (v == 0) {
        lcd_write_char('0');
        return;
    }
    while (v > 0 && i < 11U) {
        buf[i++] = (char)('0' + (v % 10));
        v /= 10;
    }
    while (i > 0U) {
        lcd_write_char(buf[--i]);
    }
}

void lcd_create_char(uint8_t slot, const uint8_t bitmap[8]) {
    lcd_cmd((uint8_t)(0x40U | ((slot & 0x07U) << 3)));
    for (uint8_t i = 0; i < 8U; i++) {
        lcd_send(bitmap[i], 1);
    }
}
