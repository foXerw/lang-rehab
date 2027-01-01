#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    Node c = {2, NULL}, b = {2, &c}, a = {4, &b};
    CHECK(find_node(&a,2) == &b);
    CHECK(find_node(&a,4) == &a);
    CHECK(find_node(&a,9) == NULL);
    CHECK(find_node(NULL,0) == NULL);
    puts("PASS");
    return 0;
}
