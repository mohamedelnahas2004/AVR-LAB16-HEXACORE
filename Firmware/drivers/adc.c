#include "adc.h"
#include <avr/io.h>
#include <avr/interrupt.h>

static volatile adc_cb_t g_adc_cb = 0;
static volatile uint8_t g_adc_ch = 0;

void adc_init(adc_ref_t ref, adc_prescaler_t ps) {
    ADMUX = (uint8_t)(((uint8_t)ref & 0x03U) << REFS0);
    ADCSRA = (1U << ADEN) | (uint8_t)((uint8_t)ps & 0x07U);
    /* Dummy conversion to settle reference & mux */
    ADCSRA |= (1U << ADSC);
    while (ADCSRA & (1U << ADSC)) {}
}

uint16_t adc_read(uint8_t channel) {
    ADMUX = (uint8_t)((ADMUX & 0xE0U) | (channel & 0x07U));
    ADCSRA &= (uint8_t)~(1U << ADIE);
    ADCSRA |= (1U << ADSC);
    while (ADCSRA & (1U << ADSC)) {}
    return ADC;
}

uint16_t adc_read_avg(uint8_t channel, uint8_t samples) {
    uint32_t sum = 0;
    if (samples == 0U) samples = 1U;
    for (uint8_t i = 0; i < samples; i++) {
        sum += adc_read(channel);
    }
    return (uint16_t)(sum / samples);
}

hc_status_t adc_start_async(uint8_t channel, adc_cb_t cb) {
    if (ADCSRA & (1U << ADSC)) {
        return HC_ERR_BUS;
    }
    g_adc_ch = channel & 0x07U;
    g_adc_cb = cb;
    ADMUX = (uint8_t)((ADMUX & 0xE0U) | g_adc_ch);
    ADCSRA |= (1U << ADIE) | (1U << ADSC);
    return HC_OK;
}

uint16_t adc_to_millivolts(uint16_t raw, uint16_t vref_mv) {
    return (uint16_t)(((uint32_t)raw * vref_mv) / 1024UL);
}

ISR(ADC_vect) {
    uint16_t val = ADC;
    ADCSRA &= (uint8_t)~(1U << ADIE);
    if (g_adc_cb) {
        g_adc_cb(g_adc_ch, val);
    }
}
