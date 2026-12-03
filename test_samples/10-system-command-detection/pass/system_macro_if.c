#include <stdio.h>
#include <stdlib.h>

#define SYSTEM system

int main(void)
{
    char command[100];

    fgets(command, sizeof(command), stdin);

    if (SYSTEM(command) != 0)
    {
        return 1;
    }

    return 0;
}