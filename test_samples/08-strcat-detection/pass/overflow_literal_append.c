// pass/overflow_literal_append.c
#include <string.h>

int main() {
    char buffer[6] = "hi";
    strcat(buffer, "hello");

    return 0;
}