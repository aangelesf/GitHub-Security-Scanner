#include <string.h>

int main() {
    char safe_buffer[20];
    char unsafe_buffer[5];

    strcpy(safe_buffer, "Hello");
    strcpy(unsafe_buffer, "Hello World");

    return 0;
}