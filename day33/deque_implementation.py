"""
Day 33: Deque Implementation
Program: Implement double-ended queue (deque)
"""

class Deque:
    def __init__(self):
        self.items = []
    
    def add_front(self, item):
        self.items.insert(0, item)
    
    def add_rear(self, item):
        self.items.append(item)
    
    def remove_front(self):
        if self.is_empty():
            return None
        return self.items.pop(0)
    
    def remove_rear(self):
        if self.is_empty():
            return None
        return self.items.pop()
    
    def peek_front(self):
        if self.is_empty():
            return None
        return self.items[0]
    
    def peek_rear(self):
        if self.is_empty():
            return None
        return self.items[-1]
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)

if __name__ == "__main__":
    dq = Deque()
    dq.add_front(1)
    dq.add_rear(2)
    dq.add_front(3)
    print(f"Front: {dq.peek_front()}, Rear: {dq.peek_rear()}")
    print(f"Remove front: {dq.remove_front()}")

