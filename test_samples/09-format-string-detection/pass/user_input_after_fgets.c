#include <stdio.h>

int main() {
    char message[50];

    fgets(message, sizeof(message), stdin);

    printf(message);

    return 0;
}