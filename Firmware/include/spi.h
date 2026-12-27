#ifndef HEXACORE_SPI_H
#define HEXACORE_SPI_H

#include <stdint.h>
#include "hexacore_types.h"

typedef enum {
    SPI_MODE_0 = 0,  /* CPOL=0, CPHA=0 */
    SPI_MODE_1 = 1,  /* CPOL=0, CPHA=1 */
    SPI_MODE_2 = 2,  /* CPOL=1, CPHA=0 */
    SPI_MODE_3 = 3   /* CPOL=1, CPHA=1 */
} spi_mode_t;

typedef enum {
    SPI_CLK_DIV4   = 0,  /* 4 MHz @ 16 MHz */
    SPI_CLK_DIV16  = 1,  /* 1 MHz @ 16 MHz */
    SPI_CLK_DIV64  = 2,  /* 250 kHz @ 16 MHz */
    SPI_CLK_DIV128 = 3   /* 125 kHz @ 16 MHz */
} spi_clk_div_t;

void spi_init_master(spi_mode_t mode, spi_clk_div_t div, bool lsb_first);
void spi_init_slave(spi_mode_t mode, bool lsb_first);
uint8_t spi_transfer(uint8_t data);
void spi_transfer_buf(const uint8_t *tx, uint8_t *rx, uint8_t len);
void spi_ss_low(void);
void spi_ss_high(void);

#endif /* HEXACORE_SPI_H */
