#ifndef HEXACORE_BUZZER_H
#define HEXACORE_BUZZER_H

#include <stdint.h>

/* Passive piezo buzzer (LS1) on PD7/OC2 via JP4 & Q1 (2N3904) */
void buzzer_init(void);
void buzzer_tone(uint16_t freq_hz);
void buzzer_stop(void);
void buzzer_beep(uint16_t freq_hz, uint16_t duration_ms);

#endif /* HEXACORE_BUZZER_H */
