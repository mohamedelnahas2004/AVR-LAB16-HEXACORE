/**
 * 04_timer_interrupt — Non-blocking multi-rate LED blink using Timer0 1 ms CTC tick.
 * LED0 toggles every 250 ms; LED1 toggles every 1000 ms.
 */
#include "board_config.h"
#include "gpio.h"
#include "timer.h"
#include <avr/interrupt.h>

int main(void) {
    gpio_set_mode(GPIO_PORT_B, HC_LED0_BIT, GPIO_OUTPUT);
    gpio_set_mode(GPIO_PORT_B, HC_LED1_BIT, GPIO_OUTPUT);
    timer0_init_ctc_ms();
    sei();

    uint32_t t_fast = 0, t_slow = 0;
    while (1) {
        uint32_t now = timer0_millis();
        if ((now - t_fast) >= 250UL) {
            t_fast = now;
            gpio_toggle(GPIO_PORT_B, HC_LED0_BIT);
        }
        if ((now - t_slow) >= 1000UL) {
            t_slow = now;
            gpio_toggle(GPIO_PORT_B, HC_LED1_BIT);
        }
    }
}
