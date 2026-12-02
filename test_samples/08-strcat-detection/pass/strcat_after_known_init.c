// pass/strcat_after_known_init.c
#include <string.h>

int main() {
    char buffer[8] = "hello";
    strcat(buffer, "abc");

    return 0;
}