#include <stdio.h>
#include <string.h>

void unsafe_function()
{
    char input[100];

    fgets(input, sizeof(input), stdin);
    printf(input);
}

void safe_function()
{
    char input[100];

    strcpy(input, "fixedstring");
    printf(input);
}