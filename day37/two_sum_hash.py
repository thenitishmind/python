"""
Day 37: Two Sum using Hash Map
Program: Find two numbers that sum to target using hash map
"""

def two_sum(nums, target):
    num_map = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    
    return []

if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9
    print(f"Numbers: {nums}, Target: {target}")
    print(f"Indices: {two_sum(nums, target)}")

