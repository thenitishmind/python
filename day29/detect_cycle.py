"""
Day 29: Detect Cycle in Linked List
Program: Detect if linked list has a cycle (Floyd's algorithm)
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def has_cycle(head):
    if not head or not head.next:
        return False
    
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False

def find_cycle_start(head):
    if not head or not head.next:
        return None
    
    slow = fast = head
    
    # Find meeting point
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None
    
    # Find cycle start
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next
    
    return slow

if __name__ == "__main__":
    # Create cycle: 1 -> 2 -> 3 -> 4 -> 2
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = head.next  # Cycle back to node 2
    
    print(f"Has cycle: {has_cycle(head)}")
    cycle_start = find_cycle_start(head)
    print(f"Cycle starts at node with value: {cycle_start.val if cycle_start else None}")

