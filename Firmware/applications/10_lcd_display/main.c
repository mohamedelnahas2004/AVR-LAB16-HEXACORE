/**
 * 10_lcd_display — 16x2 HD44780 LCD demo on J9 (PC2..PC7, 4-bit write-only).
 * IMPORTANT: Disable JTAGEN fuse (HFUSE=0xD9) to free PC2..PC5!
 */
#include "board_config.h"
#include "lcd16x2.h"
#include "timer.h"
#include <avr/interrupt.h>
#include <util/delay.h>

static const uint8_t deg_char[8] = {
    0x06, 0x09, 0x09, 0x06, 0x00, 0x00, 0x00, 0x00
};

int main(void) {
    lcd_init();
    lcd_create_char(0, deg_char);
    timer0_init_ctc_ms();
    sei();

    lcd_set_cursor(0, 0);
    lcd_write_str("AVR-LAB16");
    lcd_set_cursor(0, 10);
    lcd_write_str("16MHz");

    uint32_t last = 0;
    uint32_t sec = 0;
    while (1) {
        uint32_t now = timer0_millis();
        if ((now - last) >= 1000UL) {
            last = now;
            lcd_set_cursor(1, 0);
            lcd_write_str("Uptime: ");
            lcd_write_int((int32_t)sec++);
            lcd_write_str(" s   ");
        }
    }
}
