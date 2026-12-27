#ifndef HEXACORE_ADC_H
#define HEXACORE_ADC_H

#include <stdint.h>
#include "hexacore_types.h"

typedef enum {
    ADC_REF_AREF     = 0,  /* External AREF pin (C5) */
    ADC_REF_AVCC     = 1,  /* AVCC with external cap on AREF (default 5V) */
    ADC_REF_INT_2V56 = 3   /* Internal 2.56V reference with cap on AREF */
} adc_ref_t;

typedef enum {
    ADC_PS_2   = 1,
    ADC_PS_4   = 2,
    ADC_PS_8   = 3,
    ADC_PS_16  = 4,
    ADC_PS_32  = 5,
    ADC_PS_64  = 6,
    ADC_PS_128 = 7   /* 16 MHz / 128 = 125 kHz (ideal 50-200 kHz range) */
} adc_prescaler_t;

typedef void (*adc_cb_t)(uint8_t channel, uint16_t result);

void adc_init(adc_ref_t ref, adc_prescaler_t ps);
uint16_t adc_read(uint8_t channel);
uint16_t adc_read_avg(uint8_t channel, uint8_t samples);
hc_status_t adc_start_async(uint8_t channel, adc_cb_t cb);
uint16_t adc_to_millivolts(uint16_t raw, uint16_t vref_mv);

#endif /* HEXACORE_ADC_H */
