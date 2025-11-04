"""
Day 87: Kth Largest Element
Program: Find kth largest element using heap
"""

import heapq

def find_kth_largest(nums, k):
    heap = []
    
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    
    return heap[0]

if __name__ == "__main__":
    nums = [3, 2, 1, 5, 6, 4]
    k = 2
    print(f"{k}th largest: {find_kth_largest(nums, k)}")

