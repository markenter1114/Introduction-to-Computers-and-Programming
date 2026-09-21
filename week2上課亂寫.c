#include <stdio.h>

int main()
{
	bool valid = false;
	int order;
	while(!valid){
		scanf("%d", &order);
		if((order < 1) || (order > 4)){
			printf("invalid order\n");
			valid = false;
		}
		else{
			valid = true;
			printf("order get!");
		}
		
		 
	}
	
	return 0;
}