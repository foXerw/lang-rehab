#include <stddef.h>

size_t copy_text(char *dst, size_t cap, const char *src) {
    if (!cap) return 0;
    size_t i = 0;
    while (i < cap - 1 && src[i]) {
        dst[i] = src[i];
        ++i;
    }
    dst[i] = '\0';
    return i;
}
