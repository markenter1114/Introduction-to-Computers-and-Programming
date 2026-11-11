#include <stdio.h>

void initialize_parking(int parked_car_id[]);
void print_menu(void);
int read_option_id(void);
int park_car(int parked_car_id[],int car_id, int enter_car_cnt);
int remove_car(int parked_car_id[],int car_id);
void print_status(int parked_car_id[], int enter_car_cnt, int leave_car_cnt, int total_revenue);
int find_empty_space(int parked_car_id[]);
int find_car(int parked_car_id[], int car_id);
int next_ticket_number(void);


int main(void){
	
	int parked_car_id[11]; 
	int option_id;
	int enter_car_id;
	int enter_car_cnt = 0;
	int leave_car_cnt = 0;
	int total_revenue = 0;
	
	initialize_parking(parked_car_id);
	
	while(1){
		print_menu();
		option_id = read_option_id();
		if(option_id == 0) break;
		switch(option_id){
			case 1:{
				printf("Enter car ID:");
				scanf("%d", &enter_car_id);
				enter_car_cnt = park_car(parked_car_id, enter_car_id, enter_car_cnt);
				break;
			}
				
			case 2:{
				printf("Enter car ID:");
				scanf("%d", &enter_car_id);
				if(remove_car(parked_car_id, enter_car_id)){
					leave_car_cnt++;
					total_revenue += 60;
				}
				break;
			}
				
			case 3:
				print_status(parked_car_id, enter_car_cnt, leave_car_cnt, total_revenue);
				break;	
		}
	}
	
	return 0;
}


void initialize_parking(int parked_car_id[]){
	for(int i = 0; i <= 10; i++) parked_car_id[i] = 0;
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

int park_car(int parked_car_id[],int car_id, int enter_car_cnt){
	
	int available_space = 0;
	
	available_space = find_empty_space(parked_car_id);
	
	
	if(available_space == 0){
		printf("Sorry, the parking lot is full.\n");
	}
	else{
		
		enter_car_cnt++;
		parked_car_id[available_space] = car_id;
		printf("Car %d parked at space %d.\n", car_id, available_space);
		printf("Ticket number: %d\n", next_ticket_number());
	}
	
	return enter_car_cnt;
}



int remove_car(int parked_car_id[],int car_id){
	
	int current_space = find_car(parked_car_id, car_id);
	
	
	if(current_space == 0){
		printf("Sorry, car ID %d was not found.\n", car_id);
		return 0;
	}
	else{
		parked_car_id[current_space] = 0;
		printf("Car %d left space %d.\n", car_id, current_space);
		printf("Parking fee: $60.\n");
		return 1;
	}
}


void print_status(int parked_car_id[], int enter_car_cnt, int leave_car_cnt, int total_revenue){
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

int find_empty_space(int parked_car_id[]){
	for(int i = 1; i <= 10; i++){
		if(parked_car_id[i] == 0) return i;
	}
	return 0;	
}

int find_car(int parked_car_id[], int car_id){
	for(int i = 1; i <= 10; i++){
		if(parked_car_id[i] == car_id) return i;
	}
	return 0;
}


int next_ticket_number(void){
	static int ticket_number = 100;
	ticket_number++;
	return ticket_number;
}
