"""
Day 40: Subarray Sum Equals K
Program: Count subarrays with sum equal to k
"""

def subarray_sum(nums, k):
    count = 0
    prefix_sum = 0
    sum_map = {0: 1}
    
    for num in nums:
        prefix_sum += num
        if prefix_sum - k in sum_map:
            count += sum_map[prefix_sum - k]
        
        sum_map[prefix_sum] = sum_map.get(prefix_sum, 0) + 1
    
    return count

if __name__ == "__main__":
    nums = [1, 1, 1]
    k = 2
    print(f"Array: {nums}, K: {k}")
    print(f"Number of subarrays: {subarray_sum(nums, k)}")

