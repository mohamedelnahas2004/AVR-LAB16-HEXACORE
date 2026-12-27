#ifndef HEXACORE_GPIO_H
#define HEXACORE_GPIO_H

#include <stdint.h>
#include <stdbool.h>

typedef enum {
    GPIO_PORT_A = 0,
    GPIO_PORT_B = 1,
    GPIO_PORT_C = 2,
    GPIO_PORT_D = 3
} gpio_port_t;

typedef enum {
    GPIO_INPUT = 0,
    GPIO_INPUT_PULLUP = 1,
    GPIO_OUTPUT = 2
} gpio_mode_t;

void gpio_set_mode(gpio_port_t port, uint8_t pin, gpio_mode_t mode);
void gpio_write(gpio_port_t port, uint8_t pin, bool level);
bool gpio_read(gpio_port_t port, uint8_t pin);
void gpio_toggle(gpio_port_t port, uint8_t pin);

void gpio_port_set_dir(gpio_port_t port, uint8_t ddr_mask);
void gpio_port_write(gpio_port_t port, uint8_t value);
uint8_t gpio_port_read(gpio_port_t port);

#endif /* HEXACORE_GPIO_H */
