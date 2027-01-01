#include <stddef.h>

typedef struct Node { int value; struct Node *next; } Node;

const Node *find_node(const Node *head, int key) {
    while (head && head->value != key) head = head->next;
    return head;
}
