#include <stdio.h>
#include <stdlib.h>

static inline void run_command() {
    char command[100];

    fgets(command, sizeof(command), stdin);
    system(command);
}