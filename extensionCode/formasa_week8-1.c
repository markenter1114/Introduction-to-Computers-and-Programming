#include <stdio.h>
#include <stdlib.h>
void swap_values(int *val1, int *val2);

int main(){
	
	int N;
	scanf("%d", &N);
	int *arr = malloc(N*sizeof(int));
	
	for(int i = 0; i < N; i++){
		scanf("%d", (arr+i)); 
	}
	
	int i, j;
	scanf("%d%d", &i, &j);
	
	swap_values((arr+i), (arr+j));
	
	for(int i = 0; i < N; i++){
		printf("%d ", *(arr+i));
	}
	
	free(arr);
	
	return 0;
}

void swap_values(int *val1, int *val2){
	int temp = *val1;
	*val1 = *val2;
	*val2 = temp;
	
}