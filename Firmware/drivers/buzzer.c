#include "buzzer.h"
#include "board_config.h"
#include <avr/io.h>
#include <util/delay.h>

void buzzer_init(void) {
    HC_BUZZER_DDR |= (1U << HC_BUZZER_BIT);
    HC_BUZZER_PORT &= (uint8_t)~(1U << HC_BUZZER_BIT);
}

void buzzer_tone(uint16_t freq_hz) {
    if (freq_hz < 100U) {
        buzzer_stop();
        return;
    }
    /* Toggle OC2 (PD7) on Compare Match in CTC mode.
     * f_out = F_CPU / (2 * N * (1 + OCR2)) -> use N=64 for ~490 Hz..125 kHz, N=256 for lower */
    uint8_t cs;
    uint32_t presc;
    if (freq_hz >= 500U) {
        cs = (1U << CS22); /* /64 */
        presc = 64UL;
    } else {
        cs = (1U << CS22) | (1U << CS21); /* /256 */
        presc = 256UL;
    }
    uint32_t ocr = (F_CPU / (2UL * presc * freq_hz)) - 1UL;
    if (ocr > 255UL) ocr = 255UL;
    OCR2 = (uint8_t)ocr;
    TCCR2 = (1U << WGM21) | (1U << COM20) | cs;
}

void buzzer_stop(void) {
    TCCR2 = 0;
    HC_BUZZER_PORT &= (uint8_t)~(1U << HC_BUZZER_BIT);
}

void buzzer_beep(uint16_t freq_hz, uint16_t duration_ms) {
    buzzer_tone(freq_hz);
    while (duration_ms--) {
        _delay_ms(1);
    }
    buzzer_stop();
}
