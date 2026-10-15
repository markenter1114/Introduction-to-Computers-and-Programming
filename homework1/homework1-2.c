#include <stdio.h>

int main()
{
	int feet, inches;
	scanf("%d%d", &feet, &inches);
	
	float height; // presents in cm
	height = (feet * 30.48) + (inches * 2.54);
	printf("%.1f", height);
	
	
	return 0;
}