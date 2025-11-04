"""
Day 86: Heap Implementation
Program: Implement min heap
"""

import heapq

class MinHeap:
    def __init__(self):
        self.heap = []
    
    def push(self, val):
        heapq.heappush(self.heap, val)
    
    def pop(self):
        return heapq.heappop(self.heap)
    
    def peek(self):
        return self.heap[0]
    
    def size(self):
        return len(self.heap)

if __name__ == "__main__":
    heap = MinHeap()
    heap.push(3)
    heap.push(1)
    heap.push(4)
    heap.push(2)
    
    print(f"Min: {heap.peek()}")
    print(f"Popped: {heap.pop()}")

