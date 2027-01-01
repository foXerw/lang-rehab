#include <stdint.h>

uint32_t read_be(const uint8_t *p) {
    uint32_t value = 0;
    for (int i = 0; i < 4; ++i) value = (value << 8) | p[i];
    return value;
}
