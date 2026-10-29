//this test is to see if the scanner dettects the possibility of gets() being a vulnerabilty 
#include <stdio.h>

int main() {
    char buffer[10];

    gets(buffer);
    printf("Testing // after"); //gets(buffer);

    return 0;
}