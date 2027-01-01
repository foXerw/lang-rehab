#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    CHECK(occurrences("banana",'a') == 3);
    CHECK(occurrences("",'x') == 0);
    CHECK(occurrences("ok",'\0') == 0);
    CHECK(occurrences("a\0a",'a') == 1);
    puts("PASS");
    return 0;
}
