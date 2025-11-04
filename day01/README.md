# Day 1: Array Basics

## 🎯 Learning Objectives

By the end of this lesson, you will understand:
- How to create arrays (lists) in Python
- Basic array operations: access, modify, iterate
- Array indexing and slicing
- Common array methods and properties

## 📖 Concepts Covered

### Arrays in Python
Python uses **lists** as dynamic arrays. Unlike some other languages, Python lists can:
- Store different data types in the same list
- Grow and shrink dynamically
- Support negative indexing

### Key Operations
1. **Creation**: `arr = [1, 2, 3, 4, 5]`
2. **Access**: `arr[0]` (first element), `arr[-1]` (last element)
3. **Modification**: `arr[0] = 10`
4. **Length**: `len(arr)`
5. **Iteration**: `for item in arr:`

## 💻 Code Example

```python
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
```

## 🚀 Running the Code

```bash
cd day01
python array_basics.py
```

**Expected Output:**
```
First element: 1
Last element: 5
Modified array: [10, 2, 3, 4, 5]
Array length: 5
Array elements:
Index 0: 10
Index 1: 2
Index 2: 3
Index 3: 4
Index 4: 5
```

## 🧠 Practice Exercises

### Exercise 1: Basic Operations
Create a program that:
1. Creates an array of your favorite numbers
2. Prints the first and last elements
3. Changes the middle element
4. Prints the entire modified array

### Exercise 2: Array Statistics
Write functions to find:
- Sum of all elements
- Average of elements
- Maximum and minimum values

### Exercise 3: Array Manipulation  
Create functions to:
- Add an element to the end
- Remove an element by value
- Insert an element at a specific position

## 🔍 Common Pitfalls

1. **Index Out of Range**: Accessing `arr[len(arr)]` will cause an error
   ```python
   # Wrong
   arr = [1, 2, 3]
   print(arr[3])  # IndexError!
   
   # Correct
   print(arr[2])  # Last element
   print(arr[-1]) # Also last element
   ```

2. **Modifying While Iterating**: Don't change list size during iteration
   ```python
   # Problematic
   for item in arr:
       if item == 2:
           arr.remove(item)  # Can skip elements
   
   # Better
   arr = [item for item in arr if item != 2]
   ```

## 📚 Additional Resources

- [Python Lists Documentation](https://docs.python.org/3/tutorial/introduction.html#lists)
- [Python List Methods](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)

## ➡️ Next Steps

Tomorrow (Day 2), we'll learn about finding maximum and minimum elements in arrays, building on today's foundation of basic array operations.

## 🏁 Completion Checklist

- [ ] Understand list creation and basic operations
- [ ] Run the provided code successfully
- [ ] Complete at least 2 practice exercises
- [ ] Experiment with different data types in lists
- [ ] Try negative indexing and slicing operations