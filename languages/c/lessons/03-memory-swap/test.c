#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    int x = 2, y = -7, z = 8;
    swap(&x, &y);
    swap(&z, &z);
    CHECK(x == -7 && y == 2);
    CHECK(z == 8);
    puts("PASS");
    return 0;
}
