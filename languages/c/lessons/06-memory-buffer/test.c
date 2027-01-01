#include <stdio.h>
#include <string.h>
#include "exercise.c"

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "FAIL: %s\n", #expr); return 1; } } while (0)

int main(void) {
    char buf[6] = "xxxx!";
    CHECK(copy_text(buf,4,"hello") == 3);
    CHECK(strcmp(buf,"hel") == 0 && buf[4] == '!');
    CHECK(copy_text(buf,4,"a") == 1 && strcmp(buf,"a") == 0);
    CHECK(copy_text(buf,1,"hi") == 0 && buf[0] == 0);
    CHECK(copy_text(NULL,0,"hi") == 0);
    puts("PASS");
    return 0;
}
