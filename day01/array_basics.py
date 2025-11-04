"""
Day 01: Array Basics
Program: Basic array operations - creation, access, and modification
"""

def array_basics():
    # Create an array
    arr = [1, 2, 3, 4, 5]
    
    # Access elements
    print(f"First element: {arr[0]}")
    print(f"Last element: {arr[-1]}")
    
    # Modify elements
    arr[0] = 10
    print(f"Modified array: {arr}")
    
    # Array length
    print(f"Array length: {len(arr)}")
    
    # Iterate through array
    print("Array elements:")
    for i, val in enumerate(arr):
        print(f"Index {i}: {val}")

if __name__ == "__main__":
    array_basics()

