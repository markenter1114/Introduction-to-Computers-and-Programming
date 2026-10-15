#include <stdio.h>

int N, Q;
int activity[105] = {0};

void summarize_range(const int *start, int length,
int *total, int *full);
const int *find_most_open(const int *start, int length);

int main(){
	
	scanf("%d%d", &N, &Q);
	for(int i = 0; i < N; i++) scanf("%d", &activity[i]);
	// start from 1
	int l,r;
	int total, full;
	const int *best_id;
	int index;
	while(Q--){
		scanf("%d%d", &l, &r);
		
		summarize_range(&activity[l-1], r-l+1, &total, &full);
		best_id = find_most_open(&activity[l-1], r-l+1);
		index = best_id - activity + 1;
		printf("%d %d %d %d\n", total, full, index , *best_id);
		
	}
	
	return 0;
}


void summarize_range(const int *start, int length,
int *total, int *full){
	
	*total = 0;
	*full = 0;
	
	const int *end = start + length;
	for(const int *p = start; p < end; p++){
		*total += *p;
		if(*p == 0) (*full) += 1;
	}
	
}

const int *find_most_open(const int *start, int length){
	const int *end = start + length;
	const int *add = start;
	for(const int *p = start; p < end; p++){
		if(*p > *add) add = p;
	}
	return add;
	
}