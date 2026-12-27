#include "gpio.h"
#include <avr/io.h>

static volatile uint8_t *ddr_reg(gpio_port_t p) {
    switch (p) {
        case GPIO_PORT_A: return &DDRA;
        case GPIO_PORT_B: return &DDRB;
        case GPIO_PORT_C: return &DDRC;
        default:          return &DDRD;
    }
}

static volatile uint8_t *port_reg(gpio_port_t p) {
    switch (p) {
        case GPIO_PORT_A: return &PORTA;
        case GPIO_PORT_B: return &PORTB;
        case GPIO_PORT_C: return &PORTC;
        default:          return &PORTD;
    }
}

static volatile uint8_t *pin_reg(gpio_port_t p) {
    switch (p) {
        case GPIO_PORT_A: return &PINA;
        case GPIO_PORT_B: return &PINB;
        case GPIO_PORT_C: return &PINC;
        default:          return &PIND;
    }
}

void gpio_set_mode(gpio_port_t port, uint8_t pin, gpio_mode_t mode) {
    uint8_t mask = (uint8_t)(1U << (pin & 7U));
    volatile uint8_t *ddr = ddr_reg(port);
    volatile uint8_t *prt = port_reg(port);
    if (mode == GPIO_OUTPUT) {
        *ddr |= mask;
    } else if (mode == GPIO_INPUT_PULLUP) {
        *ddr &= (uint8_t)~mask;
        *prt |= mask;
    } else {
        *ddr &= (uint8_t)~mask;
        *prt &= (uint8_t)~mask;
    }
}

void gpio_write(gpio_port_t port, uint8_t pin, bool level) {
    uint8_t mask = (uint8_t)(1U << (pin & 7U));
    volatile uint8_t *prt = port_reg(port);
    if (level) {
        *prt |= mask;
    } else {
        *prt &= (uint8_t)~mask;
    }
}

bool gpio_read(gpio_port_t port, uint8_t pin) {
    return ((*pin_reg(port)) & (1U << (pin & 7U))) != 0U;
}

void gpio_toggle(gpio_port_t port, uint8_t pin) {
    *port_reg(port) ^= (uint8_t)(1U << (pin & 7U));
}

void gpio_port_set_dir(gpio_port_t port, uint8_t ddr_mask) {
    *ddr_reg(port) = ddr_mask;
}

void gpio_port_write(gpio_port_t port, uint8_t value) {
    *port_reg(port) = value;
}

uint8_t gpio_port_read(gpio_port_t port) {
    return *pin_reg(port);
}
