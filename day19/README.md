# Day 19: Merge Sort Algorithm

## 🎯 Learning Objectives

By the end of this lesson, you will understand:
- The divide-and-conquer approach to problem solving
- How merge sort algorithm works
- Time and space complexity analysis
- Recursive algorithm implementation
- When to use merge sort vs other sorting algorithms

## 📖 Concepts Covered

### Merge Sort Overview
Merge Sort is a **divide-and-conquer** algorithm that:
1. **Divides** the array into two halves
2. **Recursively sorts** each half
3. **Merges** the sorted halves back together

### Algorithm Steps
1. **Base Case**: If array has 1 or 0 elements, it's already sorted
2. **Divide**: Split array into left and right halves
3. **Conquer**: Recursively sort both halves
4. **Combine**: Merge the sorted halves

### Complexity Analysis
- **Time Complexity**: O(n log n) - consistent for all cases
- **Space Complexity**: O(n) - requires additional space for merging
- **Stability**: Yes - maintains relative order of equal elements

## 💻 Code Implementation

```python
def merge_sort(arr):
    """
    Sorts an array using merge sort algorithm
    
    Args:
        arr: List of comparable elements
        
    Returns:
        New sorted list
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    """
    Merges two sorted arrays into one sorted array
    
    Args:
        left: Sorted list
        right: Sorted list
        
    Returns:
        Merged sorted list
    """
    result = []
    i = j = 0
    
    # Compare elements and merge in sorted order
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result
```

## 🚀 Running the Code

```bash
cd day19
python merge_sort.py
```

**Expected Output:**
```
Original: [64, 34, 25, 12, 22, 11, 90]
Sorted: [11, 12, 22, 25, 34, 64, 90]
```

## 📊 Algorithm Visualization

```
Initial: [64, 34, 25, 12, 22, 11, 90]

Step 1: Divide
[64, 34, 25, 12] | [22, 11, 90]

Step 2: Divide further
[64, 34] [25, 12] | [22, 11] [90]

Step 3: Divide to base case
[64] [34] [25] [12] | [22] [11] [90]

Step 4: Merge pairs
[34, 64] [12, 25] | [11, 22] [90]

Step 5: Merge groups
[12, 25, 34, 64] | [11, 22, 90]

Step 6: Final merge
[11, 12, 22, 25, 34, 64, 90]
```

## 🧠 Practice Exercises

### Exercise 1: Trace the Algorithm
Manually trace through merge sort with the array `[5, 2, 8, 1, 9]`:
1. Draw the divide steps
2. Show each merge operation
3. Count total comparisons made

### Exercise 2: Modify for Descending Order
Modify the merge function to sort in descending order:
```python
def merge_descending(left, right):
    # Your implementation here
    pass
```

### Exercise 3: Count Operations
Add counters to track:
- Number of recursive calls
- Number of comparisons
- Number of array accesses

### Exercise 4: In-Place Merge Sort
Research and implement an in-place version that uses O(1) extra space.

## 🔍 Algorithm Analysis

### Advantages of Merge Sort
✅ **Consistent Performance**: O(n log n) in all cases
✅ **Stable**: Maintains relative order of equal elements  
✅ **Predictable**: No worst-case degradation
✅ **Parallelizable**: Can be easily parallelized

### Disadvantages
❌ **Space Complexity**: Requires O(n) extra space
❌ **Not Adaptive**: Doesn't improve with partially sorted data
❌ **Overhead**: More complex than simple sorts for small arrays

### When to Use Merge Sort
- When you need guaranteed O(n log n) performance
- When stability is important
- For large datasets where consistency matters
- When you have sufficient memory available

## 🆚 Comparison with Other Sorts

| Algorithm | Best Case | Average Case | Worst Case | Space | Stable |
|-----------|-----------|--------------|------------|-------|--------|
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | No |

## 💡 Advanced Concepts

### Optimizations
1. **Hybrid Approach**: Switch to insertion sort for small subarrays
2. **Bottom-Up**: Iterative implementation without recursion
3. **Natural Merge**: Take advantage of existing sorted runs

### Applications
- **External Sorting**: For data larger than memory
- **Linked List Sorting**: Natural fit for linked structures
- **Parallel Computing**: Easy to parallelize
- **Database Systems**: Used in sorting large datasets

## 📚 Additional Resources

- [Merge Sort Visualization](https://visualgo.net/en/sorting)
- [Algorithm Analysis](https://www.khanacademy.org/computing/computer-science/algorithms/merge-sort/a/analysis-of-merge-sort)
- [GeeksforGeeks Merge Sort](https://www.geeksforgeeks.org/merge-sort/)

## ➡️ Next Steps

Tomorrow (Day 20), we'll explore **Quick Sort**, another divide-and-conquer algorithm with different trade-offs. We'll compare its performance characteristics with merge sort.

## 🏁 Completion Checklist

- [ ] Understand the divide-and-conquer approach
- [ ] Implement merge sort successfully
- [ ] Trace through the algorithm manually
- [ ] Complete at least 2 practice exercises
- [ ] Understand time/space complexity
- [ ] Compare with other sorting algorithms
- [ ] Test with different input sizes and types

## 🐛 Common Issues & Debugging

### Issue 1: Stack Overflow
**Problem**: Recursion depth exceeded for large arrays
**Solution**: Implement iterative version or increase recursion limit

### Issue 2: Incorrect Merging
**Problem**: Final array not properly sorted
**Solution**: Check boundary conditions in merge function

### Issue 3: Performance Issues
**Problem**: Slower than expected
**Solution**: Profile code and consider hybrid approaches for small subarrays