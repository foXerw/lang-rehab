#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    int a[] = {0, 3, -4, -1};
    CHECK(first_negative(a,4) == 2);
    CHECK(first_negative(a,2) == 2);
    CHECK(first_negative(a+2,2) == 0);
    CHECK(first_negative(NULL,0) == 0);
    puts("PASS");
    return 0;
}
