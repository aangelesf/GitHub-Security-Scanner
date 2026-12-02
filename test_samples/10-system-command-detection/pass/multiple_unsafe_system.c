#include <stdio.h>
#include <stdlib.h>

int main() {
    char first[100];
    char second[100];

    fgets(first, sizeof(first), stdin);
    fgets(second, sizeof(second), stdin);

    system(first);
    system(second);

    return 0;
}