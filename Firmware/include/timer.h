#ifndef HEXACORE_TIMER_H
#define HEXACORE_TIMER_H

#include <stdint.h>

typedef void (*timer_cb_t)(void);

typedef enum {
    TIMER0_PS_STOP = 0,
    TIMER0_PS_1    = 1,
    TIMER0_PS_8    = 2,
    TIMER0_PS_64   = 3,
    TIMER0_PS_256  = 4,
    TIMER0_PS_1024 = 5
} timer0_prescaler_t;

typedef enum {
    TIMER2_PS_STOP = 0,
    TIMER2_PS_1    = 1,
    TIMER2_PS_8    = 2,
    TIMER2_PS_32   = 3,
    TIMER2_PS_64   = 4,
    TIMER2_PS_128  = 5,
    TIMER2_PS_256  = 6,
    TIMER2_PS_1024 = 7
} timer2_prescaler_t;

/* Timer0: 8-bit CTC tick / overflow / Fast PWM on OC0 (PB3) */
void timer0_init_ctc_ms(void);          /* 1 kHz system tick (1 ms resolution) */
uint32_t timer0_millis(void);
void timer0_set_ovf_callback(timer_cb_t cb);
void timer0_set_comp_callback(timer_cb_t cb);
void timer0_init_ovf(timer0_prescaler_t ps);
void timer0_init_fast_pwm(timer0_prescaler_t ps, uint8_t duty);
void timer0_set_pwm_duty(uint8_t duty);

/* Timer1: 16-bit Fast PWM (ICR1 TOP) for OC1A (PD5/J8) & OC1B (PD4/J7) */
void timer1_init_pwm_50hz(void);        /* 50 Hz servo timing (1 us ticks, TOP=19999) */
void timer1_set_oc1a_us(uint16_t pulse_us);
void timer1_set_oc1b_us(uint16_t pulse_us);
void timer1_init_fast_pwm_8bit(uint16_t prescaler_bits);
void timer1_set_oc1a_duty(uint8_t duty);
void timer1_set_oc1b_duty(uint8_t duty);

/* Timer2: 8-bit CTC tone / overflow / Fast PWM on OC2 (PD7/LS1) */
void timer2_init_ctc(timer2_prescaler_t ps, uint8_t ocr2);
void timer2_set_comp_callback(timer_cb_t cb);
void timer2_set_ovf_callback(timer_cb_t cb);
void timer2_stop(void);

#endif /* HEXACORE_TIMER_H */
