/**
 * 07_uart_echo — Interrupt-driven RX ring buffer echo demo via CH340C USB-UART (JP1 fitted).
 * Type characters at 115200 8N1; MCU echoes them and mirrors ASCII value onto LEDs (PB0..PB7).
 */
#include "board_config.h"
#include "uart.h"
#include "gpio.h"
#include <avr/interrupt.h>

int main(void) {
    gpio_port_set_dir(GPIO_PORT_B, 0xFFU);
    uart_init(115200UL);
    sei();

    uart_write_str("\r\nAVR-LAB16 HEXACORE UART Echo Ready (115200 8N1)\r\n> ");
    while (1) {
        uint8_t ch;
        if (uart_read_byte(&ch) == HC_OK) {
            gpio_port_write(GPIO_PORT_B, ch);
            uart_write_byte(ch);
            if (ch == '\r') {
                uart_write_str("\n> ");
            }
        }
    }
}
