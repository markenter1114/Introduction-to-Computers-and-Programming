#include <stdio.h>
#include <string.h>
int main(){
	
	int month, day, year;
	int maxMon = 0, maxDay = 0, maxYear = 0;
	
	while(true){
		
		printf("Enter a date (mm/dd/yy):\n");
		scanf("%d/%d/%d", &month, &day, &year);
		// 特殊輸入方法 可以在scanf前面放東西
		
		
		if((month == 0) && (day == 0) && (year == 0)) break;
		
		if((month < 1) || (month > 12)){
			printf("Invalid month! Please enter again.\n");
			continue;
		}
		
		if((year*365+month*30+day) >= (maxYear*365+month*30+day)){
			maxMon = month;
			maxDay = day;
			maxYear = year;
		}
	}
	
	if(maxYear < 10)
	printf("%d/%d/0%d is the latest date", maxMon, maxDay, maxYear);
	else
	printf("%d/%d/%d is the latest date", maxMon, maxDay, maxYear);
	
	return 0;
}