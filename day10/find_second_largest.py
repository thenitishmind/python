"""
Day 10: Find Second Largest Element
Program: Find the second largest element in an array
"""

def find_second_largest(arr):
    if len(arr) < 2:
        return None
    
    largest = second_largest = float('-inf')
    
    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num
    
    return second_largest if second_largest != float('-inf') else None

if __name__ == "__main__":
    arr = [3, 7, 1, 9, 4, 6, 2]
    print(f"Array: {arr}")
    print(f"Second largest: {find_second_largest(arr)}")

