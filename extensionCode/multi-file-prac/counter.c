#include "counter.h"

static int calls = 0;

void increase(int n){
    total += n;
    calls++;
}

int get_total(void){
    return total;
}

int get_calls(void){
    return calls;
}