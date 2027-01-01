#include <stddef.h>

size_t count_if(const int *a, size_t n, int (*pred)(int)) {
    size_t count = 0;
    for (size_t i = 0; i < n; ++i) {
        if (pred(a[i])) ++count;
    }
    return count;
}
