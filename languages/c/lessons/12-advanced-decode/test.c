#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    uint8_t p[] = {0, 254, 220, 186, 152, 0, 0, 0, 0};
    CHECK(read_be(p+1) == 0xFEDCBA98u);
    CHECK(read_be(p+5) == 0);
    CHECK(read_be(p) == 0x00FEDCBAu);
    puts("PASS");
    return 0;
}
