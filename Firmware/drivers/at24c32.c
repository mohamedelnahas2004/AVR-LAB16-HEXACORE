#include "at24c32.h"
#include "twi.h"
#include "board_config.h"
#include <util/delay.h>

static hc_status_t at24c32_poll_ready(void) {
    for (uint8_t i = 0; i < 20U; i++) {
        if (twi_probe(HC_AT24C32_ADDR) == HC_OK) {
            return HC_OK;
        }
        _delay_ms(1);
    }
    return HC_ERR_TIMEOUT;
}

hc_status_t at24c32_write_byte(uint16_t mem_addr, uint8_t value) {
    return at24c32_write_page(mem_addr, &value, 1U);
}

hc_status_t at24c32_write_page(uint16_t mem_addr, const uint8_t *data, uint8_t len) {
    if (!data || len == 0U || len > AT24C32_PAGE_SIZE || (mem_addr + len) > AT24C32_SIZE_BYTES) {
        return HC_ERR_PARAM;
    }
    hc_status_t rc = twi_start();
    if (rc == HC_OK) rc = twi_write_sla((uint8_t)(HC_AT24C32_ADDR << 1));
    if (rc == HC_OK) rc = twi_write_byte((uint8_t)(mem_addr >> 8));
    if (rc == HC_OK) rc = twi_write_byte((uint8_t)(mem_addr & 0xFFU));
    for (uint8_t i = 0; i < len && rc == HC_OK; i++) {
        rc = twi_write_byte(data[i]);
    }
    twi_stop();
    if (rc != HC_OK) return rc;
    return at24c32_poll_ready();
}

hc_status_t at24c32_read_byte(uint16_t mem_addr, uint8_t *out) {
    return at24c32_read_buf(mem_addr, out, 1U);
}

hc_status_t at24c32_read_buf(uint16_t mem_addr, uint8_t *buf, uint16_t len) {
    if (!buf || len == 0U || (mem_addr + len) > AT24C32_SIZE_BYTES) {
        return HC_ERR_PARAM;
    }
    hc_status_t rc = twi_start();
    if (rc == HC_OK) rc = twi_write_sla((uint8_t)(HC_AT24C32_ADDR << 1));
    if (rc == HC_OK) rc = twi_write_byte((uint8_t)(mem_addr >> 8));
    if (rc == HC_OK) rc = twi_write_byte((uint8_t)(mem_addr & 0xFFU));
    if (rc == HC_OK) rc = twi_rep_start();
    if (rc == HC_OK) rc = twi_write_sla((uint8_t)((HC_AT24C32_ADDR << 1) | 1U));
    for (uint16_t i = 0; i < len && rc == HC_OK; i++) {
        if (i + 1U < len) {
            rc = twi_read_ack(&buf[i]);
        } else {
            rc = twi_read_nack(&buf[i]);
        }
    }
    twi_stop();
    return rc;
}
