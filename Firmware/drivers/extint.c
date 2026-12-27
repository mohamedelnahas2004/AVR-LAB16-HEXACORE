#include "extint.h"
#include "board_config.h"
#include <avr/io.h>
#include <avr/interrupt.h>

static volatile extint_cb_t g_cb0 = 0;
static volatile extint_cb_t g_cb1 = 0;
static volatile extint_cb_t g_cb2 = 0;

void extint0_init(extint_edge_t edge, extint_cb_t cb) {
    HC_BTN1_DDR &= (uint8_t)~(1U << HC_BTN1_BIT);
    HC_BTN1_PORT |= (1U << HC_BTN1_BIT); /* Enable pull-up (in addition to R17 10k) */
    g_cb0 = cb;
    MCUCR = (uint8_t)((MCUCR & ~((1U << ISC01) | (1U << ISC00))) | ((uint8_t)edge & 0x03U));
    GIFR |= (1U << INTF0);
    GICR |= (1U << INT0);
}

void extint1_init(extint_edge_t edge, extint_cb_t cb) {
    HC_BTN2_DDR &= (uint8_t)~(1U << HC_BTN2_BIT);
    HC_BTN2_PORT |= (1U << HC_BTN2_BIT);
    g_cb1 = cb;
    MCUCR = (uint8_t)((MCUCR & ~((1U << ISC11) | (1U << ISC10))) | (((uint8_t)edge & 0x03U) << ISC10));
    GIFR |= (1U << INTF1);
    GICR |= (1U << INT1);
}

void extint2_init(extint_edge_t edge, extint_cb_t cb) {
    /* SW6 on PB2 has NO external pull-up -> internal pull-up mandatory! */
    HC_BTN3_DDR &= (uint8_t)~(1U << HC_BTN3_BIT);
    HC_BTN3_PORT |= (1U << HC_BTN3_BIT);
    g_cb2 = cb;
    GICR &= (uint8_t)~(1U << INT2);
    if (edge == EXTINT_RISING) {
        MCUCSR |= (1U << ISC2);
    } else {
        MCUCSR &= (uint8_t)~(1U << ISC2);
    }
    GIFR |= (1U << INTF2);
    GICR |= (1U << INT2);
}

void extint0_enable(uint8_t en) {
    if (en) GICR |= (1U << INT0); else GICR &= (uint8_t)~(1U << INT0);
}

void extint1_enable(uint8_t en) {
    if (en) GICR |= (1U << INT1); else GICR &= (uint8_t)~(1U << INT1);
}

void extint2_enable(uint8_t en) {
    if (en) GICR |= (1U << INT2); else GICR &= (uint8_t)~(1U << INT2);
}

ISR(INT0_vect) { if (g_cb0) g_cb0(); }
ISR(INT1_vect) { if (g_cb1) g_cb1(); }
ISR(INT2_vect) { if (g_cb2) g_cb2(); }
