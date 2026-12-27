#include "uart.h"
#include "board_config.h"
#include <avr/io.h>
#include <avr/interrupt.h>
#include <util/atomic.h>

#define RX_MASK (UART_RX_BUF_SIZE - 1U)

static volatile uint8_t g_rx_buf[UART_RX_BUF_SIZE];
static volatile uint8_t g_rx_head = 0;
static volatile uint8_t g_rx_tail = 0;
static volatile uint8_t g_err_flags = 0;

void uart_init(uint32_t baud) {
    uint16_t ubrr = (uint16_t)((F_CPU / (16UL * baud)) - 1UL);
    UBRRH = (uint8_t)(ubrr >> 8);
    UBRRL = (uint8_t)(ubrr & 0xFFU);
    UCSRA = 0;
    /* 8N1 (URSEL=1 mandatory on ATmega16A to write UCSRC instead of UBRRH) */
    UCSRC = (1U << URSEL) | (1U << UCSZ1) | (1U << UCSZ0);
    UCSRB = (1U << RXEN) | (1U << TXEN) | (1U << RXCIE);
    g_rx_head = 0;
    g_rx_tail = 0;
    g_err_flags = 0;
}

ISR(USART_RXC_vect) {
    uint8_t status = UCSRA;
    uint8_t data = UDR;
    if (status & ((1U << FE) | (1U << DOR) | (1U << PE))) {
        g_err_flags |= (uint8_t)(status & ((1U << FE) | (1U << DOR) | (1U << PE)));
    }
    uint8_t next = (uint8_t)((g_rx_head + 1U) & RX_MASK);
    if (next != g_rx_tail) {
        g_rx_buf[g_rx_head] = data;
        g_rx_head = next;
    } else {
        g_err_flags |= (1U << DOR);
    }
}

void uart_write_byte(uint8_t byte) {
    while (!(UCSRA & (1U << UDRE))) {}
    UDR = byte;
}

void uart_write_str(const char *str) {
    while (*str) {
        uart_write_byte((uint8_t)*str++);
    }
}

void uart_write_uint(uint32_t val) {
    char buf[11];
    uint8_t idx = 0;
    if (val == 0U) {
        uart_write_byte('0');
        return;
    }
    while (val > 0U && idx < 10U) {
        buf[idx++] = (char)('0' + (val % 10U));
        val /= 10U;
    }
    while (idx > 0U) {
        uart_write_byte((uint8_t)buf[--idx]);
    }
}

void uart_write_int(int32_t val) {
    if (val < 0) {
        uart_write_byte('-');
        uart_write_uint((uint32_t)(-val));
    } else {
        uart_write_uint((uint32_t)val);
    }
}

void uart_write_hex8(uint8_t val) {
    static const char hex[] = "0123456789ABCDEF";
    uart_write_byte((uint8_t)hex[(val >> 4) & 0x0FU]);
    uart_write_byte((uint8_t)hex[val & 0x0FU]);
}

uint8_t uart_available(void) {
    uint8_t count;
    ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
        count = (uint8_t)((g_rx_head - g_rx_tail) & RX_MASK);
    }
    return count;
}

hc_status_t uart_read_byte(uint8_t *out) {
    if (!out) return HC_ERR_PARAM;
    hc_status_t rc = HC_ERR_EMPTY;
    ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
        if (g_rx_head != g_rx_tail) {
            *out = g_rx_buf[g_rx_tail];
            g_rx_tail = (uint8_t)((g_rx_tail + 1U) & RX_MASK);
            rc = HC_OK;
        }
    }
    return rc;
}

uint8_t uart_error_flags(void) {
    return g_err_flags;
}

void uart_clear_errors(void) {
    g_err_flags = 0;
}
