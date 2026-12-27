/**
 * 08_spi_loopback — SPI Master test on J6 (SS=PB4, MOSI=PB5, MISO=PB6, SCK=PB7).
 * Jumper J6.4 (MOSI) to J6.5 (MISO) for loopback verification!
 * Keep SW3.5..8 OFF for clean waveforms. Reports PASS/FAIL over UART (9600 8N1).
 */
#include "board_config.h"
#include "spi.h"
#include "uart.h"
#include <avr/interrupt.h>
#include <util/delay.h>

int main(void) {
    uart_init(9600UL);
    spi_init_master(SPI_MODE_0, SPI_CLK_DIV16, false);
    sei();

    uart_write_str("\r\n[HEXACORE] SPI Loopback Test (short J6.4 MOSI to J6.5 MISO)\r\n");
    uint8_t val = 0xA5U;
    while (1) {
        spi_ss_low();
        uint8_t rx = spi_transfer(val);
        spi_ss_high();

        uart_write_str("TX=0x");
        uart_write_hex8(val);
        uart_write_str(" RX=0x");
        uart_write_hex8(rx);
        uart_write_str((rx == val) ? " [PASS]\r\n" : " [NO LOOPBACK]\r\n");

        val = (uint8_t)(val + 0x11U);
        _delay_ms(1000);
    }
}
