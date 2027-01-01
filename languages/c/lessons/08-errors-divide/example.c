#include <limits.h>

int divide(int a, int b, int *out) {
    if (!out || !b || (a == INT_MIN && b == -1)) return 0;
    *out = a / b;
    return 1;
}
