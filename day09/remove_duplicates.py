"""
Day 09: Remove Duplicates
Program: Remove duplicate elements from an array
"""

def remove_duplicates(arr):
    seen = set()
    result = []
    
    for num in arr:
        if num not in seen:
            seen.add(num)
            result.append(num)
    
    return result

def remove_duplicates_sorted(arr):
    if not arr:
        return []
    
    result = [arr[0]]
    for i in range(1, len(arr)):
        if arr[i] != arr[i-1]:
            result.append(arr[i])
    
    return result

if __name__ == "__main__":
    arr = [1, 2, 2, 3, 4, 4, 5, 6, 6]
    print(f"Original: {arr}")
    print(f"Without duplicates: {remove_duplicates(arr)}")
    
    sorted_arr = sorted(arr)
    print(f"Without duplicates (sorted): {remove_duplicates_sorted(sorted_arr)}")

