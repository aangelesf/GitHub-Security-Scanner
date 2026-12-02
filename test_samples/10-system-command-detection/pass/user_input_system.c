#include <stdio.h>
#include <stdlib.h>

int main() {
    char command[100];

    fgets(command, sizeof(command), stdin);
    system(command);

    return 0;
}

// pass/argv_system.c