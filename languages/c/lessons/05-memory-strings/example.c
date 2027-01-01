#include <stddef.h>

size_t occurrences(const char *s, char ch) {
    size_t count = 0;
    for (; *s; ++s) {
        if (*s == ch) ++count;
    }
    return count;
}
