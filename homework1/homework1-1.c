#include <stdio.h>

int main()
{
    int baseFare, costPerKm, dist, passenger;
    scanf("%d%d%d%d", &baseFare, &costPerKm, &dist, &passenger);
    
    int total = baseFare + (costPerKm * dist);
    float perPerson = (total * 1.0) / passenger;
    
    printf("Total Fare = NT$%d, Each Passenger Pays = NT$%f", total, perPerson);
    
    
    return 0;
}