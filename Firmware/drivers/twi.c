#include "twi.h"
#include "board_config.h"
#include <avr/io.h>
#include <util/twi.h>

#define TWI_TIMEOUT_LOOPS 20000UL

static hc_status_t twi_wait_twint(void) {
    uint32_t t = TWI_TIMEOUT_LOOPS;
    while (!(TWCR & (1U << TWINT))) {
        if (--t == 0UL) {
            return HC_ERR_TIMEOUT;
        }
    }
    return HC_OK;
}

void twi_init(uint32_t scl_hz) {
    TWSR = 0x00; /* Prescaler = 1 */
    uint32_t twbr = ((F_CPU / scl_hz) - 16UL) / 2UL;
    if (twbr > 255UL) twbr = 255UL;
    TWBR = (uint8_t)twbr;
    TWCR = (1U << TWEN);
}

hc_status_t twi_start(void) {
    TWCR = (1U << TWINT) | (1U << TWSTA) | (1U << TWEN);
    hc_status_t rc = twi_wait_twint();
    if (rc != HC_OK) return rc;
    uint8_t st = TW_STATUS;
    return (st == TW_START || st == TW_REP_START) ? HC_OK : HC_ERR_BUS;
}

hc_status_t twi_rep_start(void) {
    return twi_start();
}

void twi_stop(void) {
    TWCR = (1U << TWINT) | (1U << TWSTO) | (1U << TWEN);
    uint32_t t = TWI_TIMEOUT_LOOPS;
    while ((TWCR & (1U << TWSTO)) && --t) {}
}

hc_status_t twi_write_sla(uint8_t sla_rw) {
    TWDR = sla_rw;
    TWCR = (1U << TWINT) | (1U << TWEN);
    hc_status_t rc = twi_wait_twint();
    if (rc != HC_OK) return rc;
    uint8_t st = TW_STATUS;
    if (st == TW_MT_SLA_ACK || st == TW_MR_SLA_ACK) return HC_OK;
    if (st == TW_MT_SLA_NACK || st == TW_MR_SLA_NACK) return HC_ERR_NACK;
    return HC_ERR_BUS;
}

hc_status_t twi_write_byte(uint8_t data) {
    TWDR = data;
    TWCR = (1U << TWINT) | (1U << TWEN);
    hc_status_t rc = twi_wait_twint();
    if (rc != HC_OK) return rc;
    uint8_t st = TW_STATUS;
    if (st == TW_MT_DATA_ACK) return HC_OK;
    if (st == TW_MT_DATA_NACK) return HC_ERR_NACK;
    return HC_ERR_BUS;
}

hc_status_t twi_read_ack(uint8_t *out) {
    if (!out) return HC_ERR_PARAM;
    TWCR = (1U << TWINT) | (1U << TWEN) | (1U << TWEA);
    hc_status_t rc = twi_wait_twint();
    if (rc != HC_OK) return rc;
    *out = TWDR;
    return HC_OK;
}

hc_status_t twi_read_nack(uint8_t *out) {
    if (!out) return HC_ERR_PARAM;
    TWCR = (1U << TWINT) | (1U << TWEN);
    hc_status_t rc = twi_wait_twint();
    if (rc != HC_OK) return rc;
    *out = TWDR;
    return HC_OK;
}

hc_status_t twi_probe(uint8_t addr7) {
    hc_status_t rc = twi_start();
    if (rc == HC_OK) {
        rc = twi_write_sla((uint8_t)(addr7 << 1));
    }
    twi_stop();
    return rc;
}
