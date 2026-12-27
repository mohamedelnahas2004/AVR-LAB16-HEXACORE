#include "timer.h"
#include "board_config.h"
#include <avr/io.h>
#include <avr/interrupt.h>
#include <util/atomic.h>

static volatile uint32_t g_ms_ticks = 0;
static volatile timer_cb_t g_t0_ovf_cb = 0;
static volatile timer_cb_t g_t0_comp_cb = 0;
static volatile timer_cb_t g_t2_ovf_cb = 0;
static volatile timer_cb_t g_t2_comp_cb = 0;

void timer0_init_ctc_ms(void) {
    /* 16 MHz / 64 = 250 kHz -> OCR0 = 249 => 1000 Hz (1 ms tick) */
    TCCR0 = (1U << WGM01) | (1U << CS01) | (1U << CS00);
    TCNT0 = 0;
    OCR0 = 249U;
    g_ms_ticks = 0;
    TIMSK |= (1U << OCIE0);
}

uint32_t timer0_millis(void) {
    uint32_t v;
    ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
        v = g_ms_ticks;
    }
    return v;
}

void timer0_set_ovf_callback(timer_cb_t cb) {
    g_t0_ovf_cb = cb;
}

void timer0_set_comp_callback(timer_cb_t cb) {
    g_t0_comp_cb = cb;
}

void timer0_init_ovf(timer0_prescaler_t ps) {
    TCCR0 = (uint8_t)(ps & 0x07U);
    TCNT0 = 0;
    TIMSK |= (1U << TOIE0);
}

void timer0_init_fast_pwm(timer0_prescaler_t ps, uint8_t duty) {
    DDRB |= (1U << PB3); /* OC0 */
    OCR0 = duty;
    TCCR0 = (1U << WGM01) | (1U << WGM00) | (1U << COM01) | (uint8_t)(ps & 0x07U);
}

void timer0_set_pwm_duty(uint8_t duty) {
    OCR0 = duty;
}

ISR(TIMER0_COMP_vect) {
    g_ms_ticks++;
    if (g_t0_comp_cb) {
        g_t0_comp_cb();
    }
}

ISR(TIMER0_OVF_vect) {
    if (g_t0_ovf_cb) {
        g_t0_ovf_cb();
    }
}

void timer1_init_pwm_50hz(void) {
    /* Fast PWM Mode 14 (TOP=ICR1), non-inverting on OC1A (PD5) & OC1B (PD4)
     * 16 MHz / 8 = 2 MHz (0.5 us/tick) -> ICR1 = 39999 => 20 ms (50 Hz) */
    DDRD |= (1U << HC_PWM1_BIT) | (1U << HC_PWM2_BIT);
    ICR1 = 39999U;
    OCR1A = 3000U; /* 1.5 ms center */
    OCR1B = 3000U;
    TCCR1A = (1U << COM1A1) | (1U << COM1B1) | (1U << WGM11);
    TCCR1B = (1U << WGM13) | (1U << WGM12) | (1U << CS11);
}

void timer1_set_oc1a_us(uint16_t pulse_us) {
    if (pulse_us < 500U)  pulse_us = 500U;
    if (pulse_us > 2500U) pulse_us = 2500U;
    OCR1A = (uint16_t)(pulse_us * 2U);
}

void timer1_set_oc1b_us(uint16_t pulse_us) {
    if (pulse_us < 500U)  pulse_us = 500U;
    if (pulse_us > 2500U) pulse_us = 2500U;
    OCR1B = (uint16_t)(pulse_us * 2U);
}

void timer1_init_fast_pwm_8bit(uint16_t prescaler_bits) {
    DDRD |= (1U << HC_PWM1_BIT) | (1U << HC_PWM2_BIT);
    TCCR1A = (1U << COM1A1) | (1U << COM1B1) | (1U << WGM10);
    TCCR1B = (1U << WGM12) | (uint8_t)(prescaler_bits & 0x07U);
    OCR1A = 0;
    OCR1B = 0;
}

void timer1_set_oc1a_duty(uint8_t duty) {
    OCR1A = duty;
}

void timer1_set_oc1b_duty(uint8_t duty) {
    OCR1B = duty;
}

void timer2_init_ctc(timer2_prescaler_t ps, uint8_t ocr2) {
    TCNT2 = 0;
    OCR2 = ocr2;
    TCCR2 = (1U << WGM21) | (uint8_t)(ps & 0x07U);
    TIMSK |= (1U << OCIE2);
}

void timer2_set_comp_callback(timer_cb_t cb) {
    g_t2_comp_cb = cb;
}

void timer2_set_ovf_callback(timer_cb_t cb) {
    g_t2_ovf_cb = cb;
}

void timer2_stop(void) {
    TCCR2 = 0;
    TIMSK &= (uint8_t)~((1U << OCIE2) | (1U << TOIE2));
}

ISR(TIMER2_COMP_vect) {
    if (g_t2_comp_cb) {
        g_t2_comp_cb();
    }
}

ISR(TIMER2_OVF_vect) {
    if (g_t2_ovf_cb) {
        g_t2_ovf_cb();
    }
}
