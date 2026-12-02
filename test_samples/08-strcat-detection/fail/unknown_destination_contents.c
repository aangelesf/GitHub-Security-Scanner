// fail/unknown_destination_contents.c
#include <string.h>

int main() {
    char buffer[10];

    strcat(buffer, "hello");

    return 0;
}