#include <stdio.h>

int main(){
	
	int n,e;
	scanf("%d%d", &n, &e);
	
	for(int i = 1; i <= n-1; i++){ // 層數
		// 把上面的頭蓋好
		for(int j = n-i; j > 0; j--){
			printf(" "); // 原本是+的地方
			for(int k = 1; k <= 2*e; k++) printf(" "); // 原本是-的地方
		}
		for(int j = 1; j <= (2*i)-1; j++){
			printf("+");
			for(int k = 1; k <= 2*e; k++) printf("-");
		}
		printf("+\n"); // 最後面的那條線的最上面
		//一層中其他的高度
		for(int j = 1; j <= e; j++){
			for(int k = n-i; k >0; k--){
				printf(" ");
				for(int l = 1; l <= 2*e; l++) printf(" ");
			}
			for(int k = 1; k <= (2*i)-1; k++){
				printf("|");
				for(int l = 1; l <= 2*e; l++) printf(" ");
			}
			printf("|\n");
		}
		
	}
	
	
	for(int i = 1; i <= (2*n)-1; i++){
		printf("+");
		for(int j = 1; j <= 2*e; j++) printf("-");
	}
	printf("+\n");
	for(int i = 1; i <= e; i++){
		for(int k = 1; k <= (2*n)-1; k++){
			printf("|");
			for(int j = 1; j <= 2*e; j++) printf(" ");
		}
		printf("|\n");
	}
	for(int i = 1; i <= (2*n)-1; i++){
		printf("+");
		for(int j = 1; j <= 2*e; j++) printf("-");
	}
	printf("+\n");
	
	for(int i = 1; i <= n-1; i++){  // 層數
		
		for(int j = 1; j <= e; j++){ // 下面直杠的地方
			for(int k = 1; k <= i; k++){
				printf(" ");
				for(int l = 1; l <= 2*e; l++) printf(" ");
			}
			for(int k = 1; k <= 2*(n-i)-1; k++){
				printf("|");
				for(int l = 1; l <= 2*e; l++) printf(" ");
			}
			printf("|\n");
		}
		
		
		for(int j = 1; j <= i; j++){
			printf(" "); 
			for(int k = 1; k <= 2*e; k++) printf(" "); 
		}
		for(int j = 1; j <= 2*(n-i)-1; j++){
			printf("+");
			for(int k = 1; k <= 2*e; k++) printf("-");
		}
		printf("+\n"); 
	}
	
	return 0;
}