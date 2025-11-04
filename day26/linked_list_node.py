"""
Day 26: Linked List Node
Program: Create and work with linked list nodes
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __repr__(self):
        return f"ListNode({self.val})"

def print_linked_list(head):
    current = head
    values = []
    while current:
        values.append(str(current.val))
        current = current.next
    print(" -> ".join(values) if values else "Empty list")

if __name__ == "__main__":
    # Create nodes
    node1 = ListNode(1)
    node2 = ListNode(2)
    node3 = ListNode(3)
    
    # Link nodes
    node1.next = node2
    node2.next = node3
    
    # Print linked list
    print_linked_list(node1)

