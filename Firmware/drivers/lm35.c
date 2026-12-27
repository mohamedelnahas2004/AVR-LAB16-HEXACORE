#include "lm35.h"
#include "adc.h"
#include "board_config.h"

void lm35_init(void) {
    /* Internal 2.56V ref gives 2.5 mV/LSB (0.25 C/LSB) for LM35DZ (10 mV/C) */
    adc_init(ADC_REF_INT_2V56, ADC_PS_128);
}

int16_t lm35_read_deci_c(uint16_t vref_mv) {
    uint16_t raw = adc_read_avg(HC_ADC_LM35_CH, 8U);
    /* LM35 outputs 10 mV per 1 C == 1 mV per 0.1 C */
    return (int16_t)adc_to_millivolts(raw, vref_mv);
}
