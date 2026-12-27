/**
 * 02_led_blink — Blink LED0 (PB0 / D6) at 1 Hz using GPIO driver.
 * Hardware: SW3.1 ON.
 */
#include "board_config.h"
#include "gpio.h"
#include <util/delay.h>

int main(void) {
    gpio_set_mode(GPIO_PORT_B, HC_LED0_BIT, GPIO_OUTPUT);
    while (1) {
        gpio_toggle(GPIO_PORT_B, HC_LED0_BIT);
        _delay_ms(500);
    }
}
