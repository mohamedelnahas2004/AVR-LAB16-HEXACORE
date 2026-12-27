/**
 * 05_pwm_servo — Sweeps Timer1 50 Hz servo pulses on J7 (PD4/OC1B) and J8 (PD5/OC1A)
 * and breathes LED3 on Timer0 Fast PWM (PB3/OC0).
 */
#include "board_config.h"
#include "timer.h"
#include <util/delay.h>

int main(void) {
    timer0_init_fast_pwm(TIMER0_PS_64, 0);
    timer1_init_pwm_50hz();

    uint16_t pulse = 1000U;
    int16_t step = 20;
    uint8_t duty = 0;
    while (1) {
        timer1_set_oc1a_us(pulse);
        timer1_set_oc1b_us((uint16_t)(3000U - pulse));
        timer0_set_pwm_duty(duty);

        pulse = (uint16_t)((int16_t)pulse + step);
        if (pulse >= 2000U) step = -20;
        else if (pulse <= 1000U) step = 20;
        duty = (uint8_t)(duty + 5U);
        _delay_ms(20);
    }
}
