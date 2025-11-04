"""
Day 50: Copy List with Random Pointer
Program: Deep copy linked list with random pointers
"""

class Node:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random

def copy_random_list(head):
    if not head:
        return None
    
    # Create mapping of old nodes to new nodes
    node_map = {}
    current = head
    
    while current:
        node_map[current] = Node(current.val)
        current = current.next
    
    # Set next and random pointers
    current = head
    while current:
        if current.next:
            node_map[current].next = node_map[current.next]
        if current.random:
            node_map[current].random = node_map[current.random]
        current = current.next
    
    return node_map[head]

if __name__ == "__main__":
    # Example usage
    node1 = Node(1)
    node2 = Node(2)
    node1.next = node2
    node1.random = node2
    node2.random = node2
    
    copied = copy_random_list(node1)
    print(f"Original: node1.val={node1.val}, random={node1.random.val if node1.random else None}")
    print(f"Copy: node1.val={copied.val}, random={copied.random.val if copied.random else None}")

