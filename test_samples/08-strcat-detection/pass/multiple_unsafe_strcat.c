// pass/multiple_unsafe_strcat.c
#include <string.h>

int main() {
    char first[5] = "abc";
    char second[6] = "hi";

    strcat(first, "de");
    strcat(second, "hello");

    return 0;
}