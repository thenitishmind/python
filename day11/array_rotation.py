"""
Day 11: Array Rotation
Program: Rotate an array by k positions
"""

def rotate_left(arr, k):
    k = k % len(arr)
    return arr[k:] + arr[:k]

def rotate_right(arr, k):
    k = k % len(arr)
    return arr[-k:] + arr[:-k]

def rotate_inplace(arr, k):
    k = k % len(arr)
    arr[:] = arr[-k:] + arr[:-k]

if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]
    k = 2
    print(f"Original: {arr}")
    print(f"Rotated left by {k}: {rotate_left(arr, k)}")
    print(f"Rotated right by {k}: {rotate_right(arr, k)}")

