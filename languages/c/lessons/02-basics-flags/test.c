#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    CHECK(allows(7,5) == 1);
    CHECK(allows(5,6) == 0);
    CHECK(allows(0,0) == 1);
    CHECK(allows(0,1) == 0);
    puts("PASS");
    return 0;
}
