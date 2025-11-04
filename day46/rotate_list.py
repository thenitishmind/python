"""
Day 46: Rotate List
Program: Rotate linked list to right by k places
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def rotate_right(head, k):
    if not head or not head.next or k == 0:
        return head
    
    # Find length and connect tail to head
    length = 1
    current = head
    while current.next:
        current = current.next
        length += 1
    
    current.next = head  # Make it circular
    
    # Find new head position
    k = k % length
    steps_to_new_head = length - k
    
    current = head
    for _ in range(steps_to_new_head - 1):
        current = current.next
    
    new_head = current.next
    current.next = None
    
    return new_head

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
    result = rotate_right(head, 2)
    print("After rotating right by 2:")
    print_list(result)

