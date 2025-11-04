"""
Day 23: Contains Duplicate
Program: Check if array contains any duplicates
"""

def contains_duplicate(arr):
    return len(arr) != len(set(arr))

def contains_duplicate_hashmap(arr):
    seen = set()
    for num in arr:
        if num in seen:
            return True
        seen.add(num)
    return False

if __name__ == "__main__":
    arr1 = [1, 2, 3, 1]
    arr2 = [1, 2, 3, 4]
    print(f"{arr1} has duplicates: {contains_duplicate(arr1)}")
    print(f"{arr2} has duplicates: {contains_duplicate(arr2)}")

