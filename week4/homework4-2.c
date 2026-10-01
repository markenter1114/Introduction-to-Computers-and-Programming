#include <stdio.h>

int counts1[26];
int counts2[26];

void read_word(int counts[26]);
bool equal_array(int counts1[26], int counts2[26]);

int main(){
	
	
	printf("Enter first word:\n");
	read_word(counts1);
	printf("Enter second word:\n");
	read_word(counts2);
	
	if(equal_array(counts1, counts2)){
		printf("The words are anagram.");
	}
	else{
		printf("The words are not anagram.");
	}
	
	return 0;
}

void read_word(int counts[26]){
	char str[100];
	scanf("%s", str);
	for(int i = 0; str[i] != '\0'; i++){
		counts[str[i]-'a']++;
	}
}

bool equal_array(int counts1[26], int counts2[26]){
	for(int i = 0; i < 26; i++){
		counts1[i] -= counts2[i];
		if(counts1[i] != 0){
			return false;
		}
	}	
	
	return true;
}



