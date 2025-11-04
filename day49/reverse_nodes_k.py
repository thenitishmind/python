"""
Day 49: Reverse Nodes in k-Group
Program: Reverse nodes in groups of k
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_k_group(head, k):
    def has_enough_nodes(node, k):
        count = 0
        while node and count < k:
            node = node.next
            count += 1
        return count == k
    
    if not head or not has_enough_nodes(head, k):
        return head
    
    prev = None
    current = head
    count = 0
    
    while current and count < k:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
        count += 1
    
    head.next = reverse_k_group(current, k)
    
    return prev

def print_list(head):
    values = []
    while head:
        values.append(str(head.val))
        head = head.next
    print(" -> ".join(values))

if __name__ == "__main__":
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = ListNode(5)
    
    print("Original:")
    print_list(head)
    result = reverse_k_group(head, 2)
    print("After reversing in groups of 2:")
    print_list(result)

