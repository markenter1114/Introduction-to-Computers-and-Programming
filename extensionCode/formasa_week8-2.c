#include <stdio.h>
#include <stdlib.h>

int main(){

    int M, N;
    scanf("%d %d", &M, &N);
    int **arr = malloc(M*sizeof(int*));
    for(int i = 0; i < M; i++){
        arr[i] = malloc(N*sizeof(int));
    }

    for(int i = 0; i < M; i++){
        for(int j = 0; j < N; j++){
            scanf("%d", &arr[i][j]);
        }
    }

    for(int i = 0; i < M; i++){
        for(int j = 0; j < N/2; j++){
            int temp = *(*(arr+i)+j);
            *(*(arr+i)+j) = *(*(arr+i)+N-1-j);
            *(*(arr+i)+N-1-j) = temp;
        }
    }

    for(int i = 0; i < M/2; i++){
        int *temp = *(arr+i);
        *(arr+i) = *(arr+M-1-i);
        *(arr+M-1-i) = temp;
    }

    for(int i = 0; i < M; i++){
        for(int j = 0; j < N; j++){
            printf("%d ", *(*(arr+i)+j));
        }
        printf("\n");
    }

    free(arr);
    return 0;
}