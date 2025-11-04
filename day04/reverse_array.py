"""
Day 04: Reverse Array
Program: Reverse an array in-place
"""

def reverse_array(arr):
    left = 0
    right = len(arr) - 1
    
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    
    return arr

def reverse_array_slice(arr):
    return arr[::-1]

if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]
    print(f"Original: {arr}")
    reversed_arr = reverse_array(arr.copy())
    print(f"Reversed: {reversed_arr}")

