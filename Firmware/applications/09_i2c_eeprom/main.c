/**
 * 09_i2c_eeprom — Tests on-board AT24C32 I2C EEPROM (U4 @ 0x50) and scans I2C bus.
 * Hardware: JP3 fitted (4.7k pull-ups on PC0/SCL & PC1/SDA). Results sent over UART.
 */
#include "board_config.h"
#include "twi.h"
#include "at24c32.h"
#include "uart.h"
#include <avr/interrupt.h>
#include <util/delay.h>

int main(void) {
    uart_init(9600UL);
    twi_init(100000UL);
    sei();

    uart_write_str("\r\n[HEXACORE] TWI/I2C Scan & AT24C32 Test\r\nScanning bus...\r\n");
    for (uint8_t addr = 0x08U; addr < 0x78U; addr++) {
        if (twi_probe(addr) == HC_OK) {
            uart_write_str("  Found device at 0x");
            uart_write_hex8(addr);
            uart_write_str("\r\n");
        }
    }

    uint8_t boot_cnt = 0;
    if (at24c32_read_byte(0x0000U, &boot_cnt) == HC_OK) {
        boot_cnt++;
        if (at24c32_write_byte(0x0000U, boot_cnt) == HC_OK) {
            uart_write_str("AT24C32 boot count updated to: ");
            uart_write_uint(boot_cnt);
            uart_write_str("\r\n");
        } else {
            uart_write_str("AT24C32 write ERROR\r\n");
        }
    } else {
        uart_write_str("AT24C32 read ERROR (check JP3 pull-ups)\r\n");
    }

    const uint8_t msg[] = "HEXACORE";
    uint8_t rb[8] = {0};
    if (at24c32_write_page(0x0020U, msg, 8U) == HC_OK &&
        at24c32_read_buf(0x0020U, rb, 8U) == HC_OK) {
        uart_write_str("Page R/W test: ");
        for (uint8_t i = 0; i < 8U; i++) uart_write_byte(rb[i]);
        uart_write_str("\r\n");
    }

    while (1) { _delay_ms(1000); }
}
