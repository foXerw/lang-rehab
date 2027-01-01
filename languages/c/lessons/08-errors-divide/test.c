#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    int n = 5;
    CHECK(divide(-7,2,&n) == 1 && n == -3);
    CHECK(divide(1,0,&n) == 0 && n == -3);
    CHECK(divide(INT_MIN,-1,&n) == 0 && n == -3);
    CHECK(divide(3,1,NULL) == 0);
    puts("PASS");
    return 0;
}
