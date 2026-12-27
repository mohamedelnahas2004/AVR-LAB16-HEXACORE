#include "spi.h"
#include "board_config.h"
#include <avr/io.h>

void spi_init_master(spi_mode_t mode, spi_clk_div_t div, bool lsb_first) {
    HC_SPI_DDR |= (1U << HC_SPI_SS_BIT) | (1U << HC_SPI_MOSI_BIT) | (1U << HC_SPI_SCK_BIT);
    HC_SPI_DDR &= (uint8_t)~(1U << HC_SPI_MISO_BIT);
    HC_SPI_PORT |= (1U << HC_SPI_SS_BIT); /* Idle SS high */

    uint8_t spcr = (1U << SPE) | (1U << MSTR);
    if (lsb_first) spcr |= (1U << DORD);
    spcr |= (uint8_t)(((uint8_t)mode & 0x03U) << CPHA);
    spcr |= (uint8_t)((uint8_t)div & 0x03U);
    SPSR &= (uint8_t)~(1U << SPI2X);
    SPCR = spcr;
}

void spi_init_slave(spi_mode_t mode, bool lsb_first) {
    HC_SPI_DDR |= (1U << HC_SPI_MISO_BIT);
    HC_SPI_DDR &= (uint8_t)~((1U << HC_SPI_SS_BIT) | (1U << HC_SPI_MOSI_BIT) | (1U << HC_SPI_SCK_BIT));

    uint8_t spcr = (1U << SPE);
    if (lsb_first) spcr |= (1U << DORD);
    spcr |= (uint8_t)(((uint8_t)mode & 0x03U) << CPHA);
    SPCR = spcr;
}

uint8_t spi_transfer(uint8_t data) {
    SPDR = data;
    while (!(SPSR & (1U << SPIF))) {}
    return SPDR;
}

void spi_transfer_buf(const uint8_t *tx, uint8_t *rx, uint8_t len) {
    for (uint8_t i = 0; i < len; i++) {
        uint8_t b = spi_transfer(tx ? tx[i] : 0xFFU);
        if (rx) rx[i] = b;
    }
}

void spi_ss_low(void) {
    HC_SPI_PORT &= (uint8_t)~(1U << HC_SPI_SS_BIT);
}

void spi_ss_high(void) {
    HC_SPI_PORT |= (1U << HC_SPI_SS_BIT);
}
