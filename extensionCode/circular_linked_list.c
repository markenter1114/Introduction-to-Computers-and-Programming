#include <stdio.h>
#include <stdlib.h>

typedef struct Node{
    int id;
    struct Node *next;

}Node;

int N, K;

int main(){
    scanf("%d %d", &N, &K);

    Node *head = NULL;
    Node *tail = NULL;
    for(int i = 1; i <= N; i++){
        Node *newNode = malloc(sizeof(Node));
        newNode->id = i;
        newNode ->next = NULL;
        
        if(head == NULL){
            head = newNode;
        }else{
            tail->next = newNode;
        }
        tail = newNode;
    }
    tail->next = head;

    Node *cur = head;
    Node *prev = tail;
    int cnt = 1;
    while(cur->next != cur){
        if(cnt == K){
            printf("%d ", cur->id);
            cur = cur->next;
            free(prev->next);
            prev->next = cur;
            cnt = 1;
        }else{
            cur = cur->next;
            prev = prev->next;
            cnt++;
        }
    }

    printf("\nSurvivor: %d", cur->id);
    free(cur);

    return 0;
}

