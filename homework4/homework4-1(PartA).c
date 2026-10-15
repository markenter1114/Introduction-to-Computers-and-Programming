#include <stdio.h>

int option_id;
int enter_car_id;
int parked_car_id[11]; 
/* assume that the car id would never be 0 so this function can not only 
save the car id but also know that whether this parking space has been 
used or not
*/
int enter_car_cnt;
int leave_car_cnt;
int total_revenue;

void initialize_parking(void);
void print_menu(void);
int read_option_id(void);
void park_car(int car_id);
void remove_car(int car_id);
void print_status(void);
int find_empty_space(void);
int find_car(int car_id);
int next_ticket_number(void);


int main(void){
	
	initialize_parking();
	while(1){
		print_menu();
		option_id = read_option_id();
		if(option_id == 0) break;
		switch(option_id){
			case 1:{
				printf("Enter car ID:");
				scanf("%d", &enter_car_id);
				park_car(enter_car_id);
				break;
			}
				
			case 2:{
				printf("Enter car ID:");
				scanf("%d", &enter_car_id);
				remove_car(enter_car_id);
				break;
			}
				
			case 3:
				print_status();
				break;	
		}
	}
	
	return 0;
}


void initialize_parking(void){
	for(int i = 0; i <= 10; i++) parked_car_id[i] = 0;
	enter_car_cnt = 0;
	leave_car_cnt = 0;
	total_revenue = 0;
}

void print_menu(void){
	printf("=== Parking Lot System ===\n");
	printf("1. Car enters\n2. Car leaves\n3. Show parking status\n0. Exit\n");
	printf("==========================\n");
	printf("Enter option ID (0 to finish):");
}

int read_option_id(void){
	int id;
	while(1){
		
		scanf("%d", &id);
		if(id < 0 || id > 3){
			printf("Invalid option ID. Please try again.\n");
			printf("Enter option ID:");
		}
		else{
			return id;
		}
	}
}

void park_car(int car_id){
	int available_space = 0;
	
	available_space = find_empty_space();
	
	
	if(available_space == 0){
		printf("Sorry, the parking lot is full.\n");
	}
	else{
		enter_car_cnt++;
		parked_car_id[available_space] = car_id;
		
		printf("Car %d parked at space %d.\n", car_id, available_space);
		printf("Ticket number: %d\n", next_ticket_number());
	}
	
}



void remove_car(int car_id){
	
	int current_space = find_car(car_id);
	
	
	if(current_space == 0){
		printf("Sorry, car ID %d was not found.\n", car_id);
	}
	else{
		total_revenue += 60;
		leave_car_cnt++;
		parked_car_id[current_space] = 0;
		printf("Car %d left space %d.\n", car_id, current_space);
		printf("Parking fee: $60.\n");
	}
}


void print_status(void){
		printf("=== Parking Status ===\n");
		int vacancy = 0;
		for(int i = 1; i <= 10; i++){
			printf("Space %d: ", i);
			if(parked_car_id[i] != 0){
				printf("Car %d\n", parked_car_id[i]);
			}
			else{
				printf("Empty\n");
				vacancy++;
			}
		}
		printf("\n");
		printf("Available spaces: %d\n", vacancy);
		printf("Cars entered today: %d\n", enter_car_cnt);
		printf("Cars left today: %d\n", leave_car_cnt);
		printf("Total revenue: $%d\n", total_revenue);
		
		printf("======================\n");
}

int find_empty_space(void){
	for(int i = 1; i <= 10; i++){
		if(parked_car_id[i] == 0) return i;
	}
	return 0;	
}

int find_car(int car_id){
	for(int i = 1; i <= 10; i++){
		if(parked_car_id[i] == car_id) return i;
	}
	return 0;
}


int next_ticket_number(void){
	return 100+enter_car_cnt;
}




