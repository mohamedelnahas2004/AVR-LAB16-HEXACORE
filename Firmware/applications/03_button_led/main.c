/**
 * 03_button_led — Buttons control LEDs (SW4->LED0, SW5->LED1, SW6->LED3).
 * NOTE: SW6 shares PB2 with LED2, so keep SW3.3 OFF and read PB2 with internal pull-up.
 */
#include "board_config.h"
#include "gpio.h"
#include <util/delay.h>

int main(void) {
    gpio_set_mode(GPIO_PORT_B, HC_LED0_BIT, GPIO_OUTPUT);
    gpio_set_mode(GPIO_PORT_B, HC_LED1_BIT, GPIO_OUTPUT);
    gpio_set_mode(GPIO_PORT_B, HC_LED3_BIT, GPIO_OUTPUT);

    gpio_set_mode(GPIO_PORT_D, HC_BTN1_BIT, GPIO_INPUT_PULLUP);
    gpio_set_mode(GPIO_PORT_D, HC_BTN2_BIT, GPIO_INPUT_PULLUP);
    gpio_set_mode(GPIO_PORT_B, HC_BTN3_BIT, GPIO_INPUT_PULLUP); /* Mandatory for SW6 */

    while (1) {
        gpio_write(GPIO_PORT_B, HC_LED0_BIT, !gpio_read(GPIO_PORT_D, HC_BTN1_BIT));
        gpio_write(GPIO_PORT_B, HC_LED1_BIT, !gpio_read(GPIO_PORT_D, HC_BTN2_BIT));
        gpio_write(GPIO_PORT_B, HC_LED3_BIT, !gpio_read(GPIO_PORT_B, HC_BTN3_BIT));
        _delay_ms(20);
    }
}
