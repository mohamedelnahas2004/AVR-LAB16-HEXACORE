#ifndef HEXACORE_LCD16X2_H
#define HEXACORE_LCD16X2_H

#include <stdint.h>

/* 4-bit write-only HD44780 driver for J9 (PC2=RS, PC3=E, PC4..PC7=D4..D7, RW=GND).
 * Remember to disable JTAGEN (HFUSE=0xD9) on ATmega16A before using LCD! */
void lcd_init(void);
void lcd_clear(void);
void lcd_home(void);
void lcd_set_cursor(uint8_t row, uint8_t col);
void lcd_write_char(char c);
void lcd_write_str(const char *s);
void lcd_write_int(int32_t v);
void lcd_create_char(uint8_t slot, const uint8_t bitmap[8]);

#endif /* HEXACORE_LCD16X2_H */
