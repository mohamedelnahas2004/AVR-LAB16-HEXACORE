#ifndef HEXACORE_EXTINT_H
#define HEXACORE_EXTINT_H

#include <stdint.h>

typedef void (*extint_cb_t)(void);

typedef enum {
    EXTINT_LOW_LEVEL   = 0,
    EXTINT_ANY_CHANGE  = 1, /* INT0/INT1 only */
    EXTINT_FALLING     = 2,
    EXTINT_RISING      = 3
} extint_edge_t;

void extint0_init(extint_edge_t edge, extint_cb_t cb);
void extint1_init(extint_edge_t edge, extint_cb_t cb);
void extint2_init(extint_edge_t edge, extint_cb_t cb); /* Falling or Rising only */
void extint0_enable(uint8_t en);
void extint1_enable(uint8_t en);
void extint2_enable(uint8_t en);

#endif /* HEXACORE_EXTINT_H */
