/**
 * 01_gpio_test — Sequential knight-rider sweep across LEDs D6..D13 (PB0..PB7).
 * Hardware: SW3.1..8 ON.
 */
#include "board_config.h"
#include "gpio.h"
#include <util/delay.h>

int main(void) {
    gpio_port_set_dir(GPIO_PORT_B, 0xFFU);
    gpio_port_write(GPIO_PORT_B, 0x00U);

    uint8_t idx = 0;
    int8_t dir = 1;
    while (1) {
        gpio_port_write(GPIO_PORT_B, (uint8_t)(1U << idx));
        _delay_ms(120);
        if (idx == 7U) dir = -1;
        else if (idx == 0U) dir = 1;
        idx = (uint8_t)((int8_t)idx + dir);
    }
}
