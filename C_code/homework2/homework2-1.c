#include <stdio.h>

int main()
{
	int number;
	bool check = true;
	while(check){
		
		printf("Enter a positive integer ( 0 to quit):\n");
		scanf("%d", &number);
		
		if(number == 0) break;
		if(number < 0){
			printf("Negative number is not allowed.\n");
			continue;
		}
		else{
			if(number % 2) printf("%d is odd.\n", number);
			else printf("%d is even.\n", number);
		}
	}
	
	
	
	return 0;
}