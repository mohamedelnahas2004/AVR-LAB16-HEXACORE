/**
 * 06_adc_monitor — Reads RV1 potentiometer (PA0/ADC0 via JP5) and LM35DZ (PA1/ADC1 via JP6).
 * Reports values over UART (9600 8N1) and maps pot position to LED bargraph (PB0..PB7).
 */
#include "board_config.h"
#include "adc.h"
#include "gpio.h"
#include "uart.h"
#include <avr/interrupt.h>
#include <util/delay.h>

int main(void) {
    gpio_port_set_dir(GPIO_PORT_B, 0xFFU);
    uart_init(9600UL);
    adc_init(ADC_REF_AVCC, ADC_PS_128);
    sei();

    uart_write_str("\r\n[HEXACORE] ADC Monitor (RV1=PA0, LM35=PA1)\r\n");
    while (1) {
        uint16_t pot_raw = adc_read_avg(HC_ADC_POT_CH, 8U);
        uint16_t pot_mv  = adc_to_millivolts(pot_raw, 5000U);
        uint16_t lm_raw  = adc_read_avg(HC_ADC_LM35_CH, 8U);
        uint16_t temp_dc = adc_to_millivolts(lm_raw, 5000U); /* 1 mV = 0.1 C */

        uint8_t bars = (uint8_t)((pot_raw * 9U) / 1024U);
        gpio_port_write(GPIO_PORT_B, (bars == 0U) ? 0U : (uint8_t)((1U << bars) - 1U));

        uart_write_str("POT=");
        uart_write_uint(pot_raw);
        uart_write_str(" (");
        uart_write_uint(pot_mv);
        uart_write_str(" mV)  TEMP=");
        uart_write_uint(temp_dc / 10U);
        uart_write_byte('.');
        uart_write_uint(temp_dc % 10U);
        uart_write_str(" C\r\n");
        _delay_ms(500);
    }
}
