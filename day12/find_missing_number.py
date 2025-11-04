"""
Day 12: Find Missing Number
Program: Find missing number in array of n-1 integers from 1 to n
"""

def find_missing_number(arr, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum

def find_missing_number_xor(arr, n):
    xor_all = 0
    xor_arr = 0
    
    for i in range(1, n + 1):
        xor_all ^= i
    
    for num in arr:
        xor_arr ^= num
    
    return xor_all ^ xor_arr

if __name__ == "__main__":
    arr = [1, 2, 4, 5, 6]
    n = 6
    print(f"Array: {arr}")
    print(f"Missing number: {find_missing_number(arr, n)}")
    print(f"Missing number (XOR): {find_missing_number_xor(arr, n)}")

