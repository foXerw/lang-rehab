#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    char s[] = "abc";
    char *p = clone_text(s);
    char *empty = clone_text("");
    s[0] = 'Z';
    CHECK(p && p != s && strcmp(p,"abc") == 0);
    CHECK(empty && *empty == 0);
    free(p);
    free(empty);
    puts("PASS");
    return 0;
}
