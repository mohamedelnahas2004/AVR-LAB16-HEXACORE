#ifndef HEXACORE_UART_H
#define HEXACORE_UART_H

#include <stdint.h>
#include <stdbool.h>
#include "hexacore_types.h"

#define UART_RX_BUF_SIZE 64U  /* Power of two */

void uart_init(uint32_t baud);
void uart_write_byte(uint8_t byte);
void uart_write_str(const char *str);
void uart_write_int(int32_t val);
void uart_write_uint(uint32_t val);
void uart_write_hex8(uint8_t val);

uint8_t uart_available(void);
hc_status_t uart_read_byte(uint8_t *out);
uint8_t uart_error_flags(void);
void uart_clear_errors(void);

#endif /* HEXACORE_UART_H */
