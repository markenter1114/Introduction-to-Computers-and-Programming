#include <stdio.h>

void hanoi(int n, char from, char aux, char to);

int main(){
	
	int N;
	scanf("%d", &N);
	hanoi(N, 'A', 'B', 'C');
	
	return 0;
}


void hanoi(int n, char from, char aux, char to){
	
	if(n == 0) return;
	
	hanoi(n-1, from, to, aux);
	printf("%c -> %c\n", from, to);
	hanoi(n-1, aux, from, to);
	
}