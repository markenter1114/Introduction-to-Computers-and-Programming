#include <stdio.h>
#include <string.h>

int main(){
	
	char str1[100], str2[100];
	int a[26] = {0};
	bool check = true;
	
	scanf("%s", str1);
	scanf("%s", str2);
	
	for(int i = 0; str1[i] != '\0'; i++){
		a[str1[i] - 'a']++;
		a[str2[i] - 'a']--;
	}
	
	for(int i = 0; i < 26; i++){
		if(a[i]){
			check = false;
			break;
		}
	}
	
	if(check){
		printf("The words are anagrams.");
	}else{
		printf("The words are not anagrams.");
	}
	
	return 0;
}