#ifndef HEXACORE_AT24C32_H
#define HEXACORE_AT24C32_H

#include <stdint.h>
#include "hexacore_types.h"

/* AT24C32: 32 Kbit (4096 bytes), 32-byte pages, 16-bit internal address, 7-bit addr 0x50 */
#define AT24C32_SIZE_BYTES 4096U
#define AT24C32_PAGE_SIZE  32U

hc_status_t at24c32_write_byte(uint16_t mem_addr, uint8_t value);
hc_status_t at24c32_read_byte(uint16_t mem_addr, uint8_t *out);
hc_status_t at24c32_write_page(uint16_t mem_addr, const uint8_t *data, uint8_t len);
hc_status_t at24c32_read_buf(uint16_t mem_addr, uint8_t *buf, uint16_t len);

#endif /* HEXACORE_AT24C32_H */
