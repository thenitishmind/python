"""
Day 03: Array Sum
Program: Calculate the sum of all elements in an array
"""

def array_sum(arr):
    total = 0
    for num in arr:
        total += num
    return total

def array_sum_recursive(arr, index=0):
    if index == len(arr):
        return 0
    return arr[index] + array_sum_recursive(arr, index + 1)

if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]
    print(f"Array: {arr}")
    print(f"Sum (iterative): {array_sum(arr)}")
    print(f"Sum (recursive): {array_sum_recursive(arr)}")
    print(f"Sum (built-in): {sum(arr)}")

