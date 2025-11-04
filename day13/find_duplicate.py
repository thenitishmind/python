"""
Day 13: Find Duplicate Element
Program: Find duplicate element in array of n+1 integers from 1 to n
"""

def find_duplicate(arr):
    seen = set()
    for num in arr:
        if num in seen:
            return num
        seen.add(num)
    return None

def find_duplicate_floyd(arr):
    slow = fast = arr[0]
    
    # Find intersection point
    while True:
        slow = arr[slow]
        fast = arr[arr[fast]]
        if slow == fast:
            break
    
    # Find entrance to cycle
    slow = arr[0]
    while slow != fast:
        slow = arr[slow]
        fast = arr[fast]
    
    return slow

if __name__ == "__main__":
    arr = [1, 3, 4, 2, 2]
    print(f"Array: {arr}")
    print(f"Duplicate: {find_duplicate(arr)}")
    print(f"Duplicate (Floyd): {find_duplicate_floyd(arr)}")

