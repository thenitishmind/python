"""
Day 15: Move Zeros to End
Program: Move all zeros to the end while maintaining relative order
"""

def move_zeros(arr):
    non_zero_count = 0
    
    # Move all non-zero elements to front
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[non_zero_count], arr[i] = arr[i], arr[non_zero_count]
            non_zero_count += 1
    
    return arr

if __name__ == "__main__":
    arr = [0, 1, 0, 3, 12]
    print(f"Original: {arr}")
    move_zeros(arr)
    print(f"After moving zeros: {arr}")

