#include <stdio.h>
#include <stdlib.h>

int main() {
    char command[50];

    fgets(command, sizeof(command), stdin);

    system(command);

    return 0;
}