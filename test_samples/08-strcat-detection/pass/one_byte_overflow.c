// pass/one_byte_overflow.c
#include <string.h>

int main() {
    char buffer[4] = "hi";
    strcat(buffer, "ab");

    return 0;
}