#include <stdio.h>

int Q;
int option;

int contains(const int *chosen, int count, int id);

void register_activity(int id, int *chosen, int *count,
int *total, int *remaining,
const int *fees);

void cancel_last(int *chosen, int *count, int *total,
int *remaining, const int *fees);

void print_registration(const int *chosen, int count,
int total);

void finish_registration(int *count, int *total);



int main(){
	
	int remaining[4], chosen[4], fees[4] = {40,60,80,0}, count = 0, total = 0;
	
	for(int i = 0; i < 4; i++) scanf("%d", &remaining[i]);
	
	scanf("%d", &Q);
	
	while(Q--){
		scanf("%d", &option);
		
		switch (option){
			case 1:{
				int id;
				scanf("%d", &id);
				register_activity(id, chosen, &count, &total, remaining, fees);
				break;
			}
			case 2:{
				cancel_last(chosen, &count, &total, remaining, fees);
				break;
			}
			case 3:{
				print_registration(chosen, count, total);
				break;
			}
			case 4:{
				finish_registration(&count, &total);
				break;
			}
		}
	}
	
	
	return 0;
}


int contains(const int *chosen, int count, int id){
	const int *end = chosen + count;
	for(const int *p = chosen; p < end; p++){
		if(*p == id) return 1;
	}
	return 0;
}

void register_activity(int id, int *chosen, int *count,
int *total, int *remaining,
const int *fees){
	
	if(contains(chosen, *count, id)){
		printf("ALREADY %d\n", id);
		return;
	}// 看是不是已經有了
	
	if(!remaining[id-1]){
		printf("FULL %d\n", id);
		return;
	}//看是不是沒名額了
	
	//開始update
	remaining[id-1]--;
	(*count)++;
	*total += *(fees+id-1);
	*(chosen+(*count)-1) = id;
	
	printf("REGISTERED %d\n", id);
	
}

void cancel_last(int *chosen, int *count, int *total,
int *remaining, const int *fees){
	
	if(*count == 0){
		printf("EMPTY\n");
		return;
	}
	
	int cancel_id = *(chosen+(*count)-1);
	printf("CANCELED %d\n", cancel_id);
	(*count)--;
	*total -= *(fees+cancel_id-1);
	*(remaining+cancel_id-1) += 1;
	
}

void print_registration(const int *chosen, int count,
int total){
	printf("CURRENT %d %d", count, total);
	
	if(count){
		const int *end = chosen + count;
		for(const int *p = chosen; p < end; p++) printf(" %d", *p);
	}
	
	printf("\n");
}

void finish_registration(int *count, int *total){
	printf("FINISH %d %d\n", *count, *total);
	*count = 0;
	*total = 0;
}