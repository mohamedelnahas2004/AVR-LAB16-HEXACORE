/**
 * 11_external_interrupts — Demonstrates INT0 (SW4/PD2), INT1 (SW5/PD3), INT2 (SW6/PB2).
 * Each interrupt increments an event counter or toggles an LED; main loop prints updates over UART.
 * Keep SW3.3 OFF so SW6 (PB2) is isolated from LED2.
 */
#include "board_config.h"
#include "extint.h"
#include "gpio.h"
#include "uart.h"
#include <avr/interrupt.h>
#include <util/atomic.h>

static volatile uint8_t g_ev_int0 = 0;
static volatile uint8_t g_ev_int1 = 0;
static volatile uint8_t g_ev_int2 = 0;

static void on_int0(void) { g_ev_int0 = 1; }
static void on_int1(void) { g_ev_int1 = 1; }
static void on_int2(void) { g_ev_int2 = 1; }

int main(void) {
    gpio_set_mode(GPIO_PORT_B, HC_LED0_BIT, GPIO_OUTPUT);
    gpio_set_mode(GPIO_PORT_B, HC_LED1_BIT, GPIO_OUTPUT);
    gpio_set_mode(GPIO_PORT_B, HC_LED3_BIT, GPIO_OUTPUT);

    uart_init(9600UL);
    extint0_init(EXTINT_FALLING, on_int0);
    extint1_init(EXTINT_FALLING, on_int1);
    extint2_init(EXTINT_FALLING, on_int2);
    sei();

    uart_write_str("\r\n[HEXACORE] External Interrupts Ready (SW4=INT0, SW5=INT1, SW6=INT2)\r\n");
    while (1) {
        if (g_ev_int0) {
            ATOMIC_BLOCK(ATOMIC_RESTORESTATE) { g_ev_int0 = 0; }
            gpio_toggle(GPIO_PORT_B, HC_LED0_BIT);
            uart_write_str("INT0 triggered!\r\n");
        }
        if (g_ev_int1) {
            ATOMIC_BLOCK(ATOMIC_RESTORESTATE) { g_ev_int1 = 0; }
            gpio_toggle(GPIO_PORT_B, HC_LED1_BIT);
            uart_write_str("INT1 triggered!\r\n");
        }
        if (g_ev_int2) {
            ATOMIC_BLOCK(ATOMIC_RESTORESTATE) { g_ev_int2 = 0; }
            gpio_toggle(GPIO_PORT_B, HC_LED3_BIT);
            uart_write_str("INT2 triggered!\r\n");
        }
    }
}
