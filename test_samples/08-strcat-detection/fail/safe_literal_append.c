// fail/safe_literal_append.c
#include <string.h>

int main() {
    char buffer[10] = "hi";
    strcat(buffer, "hello");

    return 0;
}