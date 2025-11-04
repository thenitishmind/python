"""
Day 14: Two Sum
Program: Find two numbers that add up to target
"""

def two_sum(arr, target):
    num_map = {}
    
    for i, num in enumerate(arr):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    
    return None

def two_sum_brute_force(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return [i, j]
    return None

if __name__ == "__main__":
    arr = [2, 7, 11, 15]
    target = 9
    print(f"Array: {arr}, Target: {target}")
    print(f"Indices: {two_sum(arr, target)}")

