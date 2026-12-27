#ifndef HEXACORE_LM35_H
#define HEXACORE_LM35_H

#include <stdint.h>

/* LM35DZ on PA1/ADC1 via JP6 (10 mV/C, 0..100 C -> 0..1000 mV).
 * Best resolution uses internal 2.56V reference (2.5 mV/LSB = 0.25 C/LSB). */
void lm35_init(void);
int16_t lm35_read_deci_c(uint16_t vref_mv); /* Returns temperature in 0.1 C units (e.g. 253 = 25.3 C) */

#endif /* HEXACORE_LM35_H */
