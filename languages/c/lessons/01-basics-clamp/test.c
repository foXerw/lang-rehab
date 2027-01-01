#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    CHECK(clamp(-9,-3,2) == -3);
    CHECK(clamp(3,-3,2) == 2);
    CHECK(clamp(-2,-3,2) == -2);
    CHECK(clamp(4,4,4) == 4);
    puts("PASS");
    return 0;
}
