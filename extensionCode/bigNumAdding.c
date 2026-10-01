#include <stdio.h>
#include <string.h>
int main(){
	
	char str1[100];
	char str2[100];
	
	scanf("%s", str1);
	scanf("%s", str2);
	
	int multiple[100] = {0};
	int duplication[100] = {0};
	
	int n1 = strlen(str1);
	
	for(int i = n1-1; i >= 0; i--){
		duplication[n1-1-i]  = str1[i] - '0';
	}
	
	int n2 = strlen(str2);
	
	for(int i = n2-1; i >= 0; i--){
		int currentNum = str2[i] - '0';
		int position = n2-1-i;
		
		for(int j = 0; j < n1; j++){
			multiple[j + position] += duplication[j]*currentNum;
			
		}
	}
	
	int i = 0;
	
	for(i; i < n1+n2-2; i++){
		multiple[i+1] += multiple[i] / 10;
		multiple[i] %= 10;
	}
	while(multiple[i] >= 10){
		multiple[i+1] += multiple[i] / 10;
		multiple[i] %= 10;
		i++;
	}
	
	for(int j = i; j >= 0; j--){
		printf("%d", multiple[j]);
	}
	
	
	
	return 0;
}


