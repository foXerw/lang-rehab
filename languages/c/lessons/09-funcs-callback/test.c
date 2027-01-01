#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

static int positive(int x) { return x > 0 ? 2 : 0; }
static int zero(int x) { return x == 0; }

int main(void) {
    int a[] = {0, 1, -2, 4};
    CHECK(count_if(a,4,positive) == 2);
    CHECK(count_if(a,4,zero) == 1);
    CHECK(count_if(NULL,0,positive) == 0);
    puts("PASS");
    return 0;
}
