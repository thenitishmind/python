"""
Day 05: Linear Search
Program: Search for an element in an array using linear search
"""

def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1

def linear_search_all(arr, target):
    indices = []
    for i, val in enumerate(arr):
        if val == target:
            indices.append(i)
    return indices

if __name__ == "__main__":
    arr = [3, 7, 1, 9, 4, 6, 2, 7]
    target = 7
    index = linear_search(arr, target)
    print(f"Array: {arr}")
    print(f"Target: {target}")
    print(f"Found at index: {index}")
    print(f"All occurrences: {linear_search_all(arr, target)}")

