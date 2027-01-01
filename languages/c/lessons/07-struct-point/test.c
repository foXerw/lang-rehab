#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    Point p = {2, 1};
    Point q = move(p, -3, 4);
    CHECK(q.x == -1 && q.y == 5);
    CHECK(p.x == 2 && p.y == 1);
    CHECK(move(p,0,0).x == 2);
    puts("PASS");
    return 0;
}
