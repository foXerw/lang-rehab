#include <stddef.h>

size_t first_negative(const int *a, size_t n) {
    for (size_t i = 0; i < n; ++i) {
        if (a[i] < 0) return i;
    }
    return n;
}
