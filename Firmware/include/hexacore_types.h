/**
 * @file    hexacore_types.h
 * @brief   Common status codes and utility macros for AVR-LAB16 HEXACORE
 */
#ifndef HEXACORE_TYPES_H
#define HEXACORE_TYPES_H

#include <stdint.h>
#include <stdbool.h>

typedef enum {
    HC_OK = 0,
    HC_ERR_TIMEOUT = -1,
    HC_ERR_PARAM   = -2,
    HC_ERR_NACK    = -3,
    HC_ERR_BUS     = -4,
    HC_ERR_EMPTY   = -5,
    HC_ERR_OVERFLOW= -6
} hc_status_t;

#define HC_ARRAY_LEN(a) (sizeof(a) / sizeof((a)[0]))

#endif /* HEXACORE_TYPES_H */
