#include <stdio.h>
#include <string.h>

typedef struct Node{
    int data;
    struct Node *next;
}Node;



int main(){

    Node a = {10, NULL};
    Node b = {20, NULL};
    Node c = {30, NULL};

    a.next = &b;
    b.next = &c;

    //create a new node 
    Node *head = &a;

    Node *newNode = malloc(sizeof(Node)); // everytime want to create a new node 
    if(newNode != NULL){
        newNode->data = 25;
        b.next = newNode;
        newNode->next = &c;
    }

    Node *cur = head;
    while(cur != NULL){
        printf("%d ", cur->data);
        cur = cur->next;
    }
   
    b.next = &c;
    free(newNode);

    printf("\n");
    cur = head;
    while(cur != NULL){
        printf("%d ", cur->data);
        cur = cur->next;
    }


    return 0;
}