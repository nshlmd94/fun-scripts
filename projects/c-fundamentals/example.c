#include <stdio.h>

#ifndef GREET
#define GREET hello
#endif

void GREET(void)
{
    printf("Hi there!\n");
}

int main(void)
{
    GREET();
    return 0;
}