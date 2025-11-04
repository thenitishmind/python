"""
Day 02: Find Maximum and Minimum in Array
Program: Find the maximum and minimum elements in an array
"""

def find_max_min(arr):
    if not arr:
        return None, None
    
    max_val = arr[0]
    min_val = arr[0]
    
    for num in arr[1:]:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num
    
    return max_val, min_val

def find_max_min_builtin(arr):
    return max(arr), min(arr)

if __name__ == "__main__":
    arr = [3, 7, 1, 9, 4, 6, 2]
    max_val, min_val = find_max_min(arr)
    print(f"Array: {arr}")
    print(f"Maximum: {max_val}, Minimum: {min_val}")

