// fail/strcat_in_block_comment.c
#include <string.h>

int main() {
    char buffer[5] = "abc";

    /*
    strcat(buffer, "def");
    */

    return 0;
}