// fail/empty_buffer_safe.c
#include <string.h>

int main() {
    char buffer[10] = "";
    strcat(buffer, "hello");

    return 0;
}