/**
 * 12_buzzer_melody — Plays a musical scale on passive piezo buzzer LS1 (PD7/OC2).
 * Hardware: JP4 fitted.
 */
#include "board_config.h"
#include "buzzer.h"
#include "gpio.h"
#include <util/delay.h>

static const uint16_t scale_hz[8] = {
    523, 587, 659, 698, 784, 880, 988, 1047 /* C5..C6 */
};

int main(void) {
    gpio_port_set_dir(GPIO_PORT_B, 0xFFU);
    buzzer_init();

    while (1) {
        for (uint8_t i = 0; i < 8U; i++) {
            gpio_port_write(GPIO_PORT_B, (uint8_t)(1U << i));
            buzzer_beep(scale_hz[i], 180U);
            _delay_ms(40);
        }
        gpio_port_write(GPIO_PORT_B, 0x00U);
        _delay_ms(1200);
    }
}
