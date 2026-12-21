#include <stdio.h>
#include "counter.h"

int main(void){

    increase(5);
    increase(10);
    increase(20);

    total += 100;

    printf("%d\n", get_total());
    printf("%d\n", get_calls());

    return 0;
}