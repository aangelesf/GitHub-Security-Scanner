#include <stdio.h>

int main() {
    char first[100];
    char second[100];

    fgets(first, sizeof(first), stdin);
    fgets(second, sizeof(second), stdin);

    printf(first);
    printf(second);

    return 0;
}