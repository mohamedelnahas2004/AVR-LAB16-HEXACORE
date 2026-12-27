#ifndef HEXACORE_TWI_H
#define HEXACORE_TWI_H

#include <stdint.h>
#include "hexacore_types.h"

void twi_init(uint32_t scl_hz);
hc_status_t twi_start(void);
hc_status_t twi_rep_start(void);
void twi_stop(void);
hc_status_t twi_write_sla(uint8_t sla_rw);
hc_status_t twi_write_byte(uint8_t data);
hc_status_t twi_read_ack(uint8_t *out);
hc_status_t twi_read_nack(uint8_t *out);
hc_status_t twi_probe(uint8_t addr7);

#endif /* HEXACORE_TWI_H */
