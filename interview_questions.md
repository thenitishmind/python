# Python Interview Questions - Easy, Medium, Hard

## Table of Contents
1. [Easy Questions](#easy-questions)
2. [Medium Questions](#medium-questions)
3. [Hard Questions](#hard-questions)

---

## Easy Questions

### 1. What is the difference between a list and a tuple in Python?

**Answer:**
- **List**: Mutable (can be changed), defined with square brackets `[]`
- **Tuple**: Immutable (cannot be changed), defined with parentheses `()`

**Example:**
```python
# List - Mutable
my_list = [1, 2, 3]
my_list[0] = 10  # This works
print(my_list)   # [10, 2, 3]

# Tuple - Immutable
my_tuple = (1, 2, 3)
# my_tuple[0] = 10  # This would raise TypeError
```

**Explanation:** Lists are used when you need to modify the data structure after creation. Tuples are used for data that shouldn't change, like coordinates or database records.

---

### 2. Write a function to check if a number is even or odd.

**Answer:**
```python
def is_even(number):
    """Check if a number is even."""
    return number % 2 == 0

# Usage
print(is_even(4))   # True
print(is_even(7))   # False
```

**Explanation:** The modulo operator `%` returns the remainder of division. If `number % 2` equals 0, the number is even; otherwise, it's odd.

---

### 3. How do you reverse a string in Python?

**Answer:**
```python
# Method 1: Slicing (most Pythonic)
def reverse_string(s):
    return s[::-1]

# Method 2: Using reversed() and join()
def reverse_string_v2(s):
    return ''.join(reversed(s))

# Method 3: Using a loop
def reverse_string_v3(s):
    result = ""
    for char in s:
        result = char + result
    return result

# Usage
text = "hello"
print(reverse_string(text))  # "olleh"
```

**Explanation:** Slicing with `[::-1]` is the most efficient and Pythonic way. The `-1` step means go backwards through the string.

---

### 4. What is the difference between `==` and `is` in Python?

**Answer:**
- `==` checks for **value equality** (content)
- `is` checks for **identity** (same object in memory)

```python
# Example
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True (same values)
print(a is b)  # False (different objects)
print(a is c)  # True (same object)
print(id(a), id(b), id(c))  # Different ids for a and b, same for a and c
```

**Explanation:** Use `==` to compare values, use `is` to check if two variables point to the same object.

---

### 5. Write a function to find the factorial of a number.

**Answer:**
```python
# Iterative approach
def factorial_iterative(n):
    if n < 0:
        return None  # Factorial not defined for negative numbers
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Recursive approach
def factorial_recursive(n):
    if n < 0:
        return None
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

# Usage
print(factorial_iterative(5))  # 120
print(factorial_recursive(5))  # 120
```

**Explanation:** Factorial of n (n!) is the product of all positive integers from 1 to n. Both iterative and recursive solutions work, but iterative is more memory-efficient.

---

## Medium Questions

### 1. Implement a function to find the second largest element in an array.

**Answer:**
```python
def find_second_largest(arr):
    """Find the second largest element in an array."""
    if len(arr) < 2:
        return None
    
    # Remove duplicates and sort
    unique_elements = list(set(arr))
    if len(unique_elements) < 2:
        return None
    
    unique_elements.sort(reverse=True)
    return unique_elements[1]

# More efficient O(n) solution
def find_second_largest_efficient(arr):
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

# Usage
arr = [64, 34, 25, 12, 22, 11, 90]
print(find_second_largest_efficient(arr))  # 64
```

**Explanation:** The efficient solution uses a single pass through the array, maintaining two variables for the largest and second largest values. Time complexity: O(n), Space complexity: O(1).

---

### 2. Write a function to check if two strings are anagrams.

**Answer:**
```python
def are_anagrams(str1, str2):
    """Check if two strings are anagrams."""
    # Remove spaces and convert to lowercase
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    # Check if lengths are equal
    if len(str1) != len(str2):
        return False
    
    # Method 1: Using sorted()
    return sorted(str1) == sorted(str2)

# Method 2: Using character count
def are_anagrams_v2(str1, str2):
    from collections import Counter
    
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    return Counter(str1) == Counter(str2)

# Method 3: Manual character counting
def are_anagrams_v3(str1, str2):
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    if len(str1) != len(str2):
        return False
    
    char_count = {}
    
    # Count characters in first string
    for char in str1:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Subtract character counts from second string
    for char in str2:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] == 0:
            del char_count[char]
    
    return len(char_count) == 0

# Usage
print(are_anagrams("listen", "silent"))  # True
print(are_anagrams("hello", "world"))    # False
```

**Explanation:** Anagrams contain the same characters with the same frequency. The sorting method is simple but O(n log n), while character counting is O(n) but uses more space.

---

### 3. Implement a binary search algorithm.

**Answer:**
```python
def binary_search(arr, target):
    """
    Binary search implementation for a sorted array.
    Returns the index of target if found, -1 otherwise.
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

# Recursive implementation
def binary_search_recursive(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

# Usage
sorted_arr = [1, 3, 5, 7, 9, 11, 13, 15]
print(binary_search(sorted_arr, 7))   # 3
print(binary_search(sorted_arr, 6))   # -1
```

**Explanation:** Binary search works by repeatedly dividing the search space in half. It requires a sorted array and has O(log n) time complexity, much faster than linear search for large datasets.

---

### 4. Find all pairs in an array that sum to a target value.

**Answer:**
```python
def find_pairs_sum(arr, target):
    """Find all pairs that sum to target value."""
    pairs = []
    seen = set()
    
    for num in arr:
        complement = target - num
        if complement in seen:
            pairs.append((min(num, complement), max(num, complement)))
        seen.add(num)
    
    # Remove duplicates
    return list(set(pairs))

# Alternative: Two pointer approach (requires sorted array)
def find_pairs_two_pointer(arr, target):
    arr.sort()
    pairs = []
    left, right = 0, len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == target:
            pairs.append((arr[left], arr[right]))
            left += 1
            right -= 1
            # Skip duplicates
            while left < right and arr[left] == arr[left - 1]:
                left += 1
            while left < right and arr[right] == arr[right + 1]:
                right -= 1
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return pairs

# Usage
arr = [1, 5, 7, -1, 5]
target = 6
print(find_pairs_sum(arr, target))  # [(1, 5), (7, -1)]
```

**Explanation:** The hash set approach is O(n) time and space. Two pointer approach is O(n log n) due to sorting but uses O(1) extra space.

---

### 5. Implement a function to merge two sorted arrays.

**Answer:**
```python
def merge_sorted_arrays(arr1, arr2):
    """Merge two sorted arrays into one sorted array."""
    merged = []
    i = j = 0
    
    # Compare elements and add smaller one to result
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            merged.append(arr1[i])
            i += 1
        else:
            merged.append(arr2[j])
            j += 1
    
    # Add remaining elements
    while i < len(arr1):
        merged.append(arr1[i])
        i += 1
    
    while j < len(arr2):
        merged.append(arr2[j])
        j += 1
    
    return merged

# In-place merge (if arr1 has enough space)
def merge_sorted_arrays_inplace(arr1, m, arr2, n):
    """
    Merge arr2 into arr1 in-place.
    arr1 has size m+n, first m elements are the array to merge.
    """
    # Start from the end
    i = m - 1  # Last element in arr1
    j = n - 1  # Last element in arr2
    k = m + n - 1  # Last position in arr1
    
    while i >= 0 and j >= 0:
        if arr1[i] > arr2[j]:
            arr1[k] = arr1[i]
            i -= 1
        else:
            arr1[k] = arr2[j]
            j -= 1
        k -= 1
    
    # Add remaining elements from arr2
    while j >= 0:
        arr1[k] = arr2[j]
        j -= 1
        k -= 1

# Usage
arr1 = [1, 3, 5, 7]
arr2 = [2, 4, 6, 8]
print(merge_sorted_arrays(arr1, arr2))  # [1, 2, 3, 4, 5, 6, 7, 8]
```

**Explanation:** This is the merge step from merge sort. Time complexity is O(m + n) where m and n are the lengths of the arrays. The in-place version is useful when you have limited memory.

---

## Hard Questions

### 1. Implement an LRU (Least Recently Used) Cache.

**Answer:**
```python
class LRUCache:
    """
    LRU Cache implementation using doubly linked list and hash map.
    Time Complexity: O(1) for both get and put operations.
    """
    
    class Node:
        def __init__(self, key=0, value=0):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None
    
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}  # key -> node
        
        # Create dummy head and tail nodes
        self.head = self.Node()
        self.tail = self.Node()
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _add_node(self, node):
        """Add node right after head."""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    def _remove_node(self, node):
        """Remove an existing node from the linked list."""
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
    
    def _move_to_head(self, node):
        """Move node to head (mark as recently used)."""
        self._remove_node(node)
        self._add_node(node)
    
    def _pop_tail(self):
        """Remove the last node before tail."""
        last_node = self.tail.prev
        self._remove_node(last_node)
        return last_node
    
    def get(self, key):
        """Get value by key and mark as recently used."""
        node = self.cache.get(key)
        
        if not node:
            return -1
        
        # Move to head (recently used)
        self._move_to_head(node)
        return node.value
    
    def put(self, key, value):
        """Put key-value pair in cache."""
        node = self.cache.get(key)
        
        if not node:
            new_node = self.Node(key, value)
            
            if len(self.cache) >= self.capacity:
                # Remove least recently used
                tail = self._pop_tail()
                del self.cache[tail.key]
            
            self.cache[key] = new_node
            self._add_node(new_node)
        else:
            # Update existing node
            node.value = value
            self._move_to_head(node)

# Usage
lru = LRUCache(2)
lru.put(1, 1)
lru.put(2, 2)
print(lru.get(1))  # 1
lru.put(3, 3)      # evicts key 2
print(lru.get(2))  # -1 (not found)
print(lru.get(3))  # 3
print(lru.get(1))  # 1
```

**Explanation:** LRU Cache uses a combination of hash map for O(1) access and doubly linked list for O(1) insertion/deletion. The most recently used items are near the head, least recently used near the tail.

---

### 2. Find the longest substring without repeating characters.

**Answer:**
```python
def longest_substring_without_repeating(s):
    """
    Find the length of the longest substring without repeating characters.
    Uses sliding window technique.
    """
    if not s:
        return 0
    
    char_map = {}
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        char = s[right]
        
        # If character is already in current window, move left pointer
        if char in char_map and char_map[char] >= left:
            left = char_map[char] + 1
        
        char_map[char] = right
        max_length = max(max_length, right - left + 1)
    
    return max_length

def longest_substring_without_repeating_detailed(s):
    """
    Returns both length and the actual substring.
    """
    if not s:
        return 0, ""
    
    char_map = {}
    left = 0
    max_length = 0
    start_index = 0
    
    for right in range(len(s)):
        char = s[right]
        
        if char in char_map and char_map[char] >= left:
            left = char_map[char] + 1
        
        char_map[char] = right
        
        if right - left + 1 > max_length:
            max_length = right - left + 1
            start_index = left
    
    return max_length, s[start_index:start_index + max_length]

# Usage
test_string = "abcabcbb"
length = longest_substring_without_repeating(test_string)
length_detailed, substring = longest_substring_without_repeating_detailed(test_string)

print(f"Length: {length}")  # 3
print(f"Substring: '{substring}'")  # 'abc'
```

**Explanation:** This uses the sliding window technique with two pointers. When we find a repeating character, we move the left pointer to avoid the repetition. Time complexity: O(n), Space complexity: O(min(m,n)) where m is the character set size.

---

### 3. Implement a function to serialize and deserialize a binary tree.

**Answer:**
```python
class TreeNode:
    """Definition for a binary tree node."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class BinaryTreeSerializer:
    """Serialize and deserialize binary tree using preorder traversal."""
    
    def serialize(self, root):
        """Encodes a tree to a single string."""
        def preorder(node):
            if not node:
                vals.append("null")
            else:
                vals.append(str(node.val))
                preorder(node.left)
                preorder(node.right)
        
        vals = []
        preorder(root)
        return ','.join(vals)
    
    def deserialize(self, data):
        """Decodes your encoded data to tree."""
        def build_tree():
            val = next(vals)
            if val == "null":
                return None
            
            node = TreeNode(int(val))
            node.left = build_tree()
            node.right = build_tree()
            return node
        
        vals = iter(data.split(','))
        return build_tree()

# Alternative: Level-order (BFS) approach
class BinaryTreeSerializerBFS:
    """Serialize using level-order traversal."""
    
    def serialize(self, root):
        if not root:
            return "[]"
        
        from collections import deque
        queue = deque([root])
        result = []
        
        while queue:
            node = queue.popleft()
            if node:
                result.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                result.append("null")
        
        # Remove trailing nulls
        while result and result[-1] == "null":
            result.pop()
        
        return '[' + ','.join(result) + ']'
    
    def deserialize(self, data):
        if data == "[]":
            return None
        
        from collections import deque
        vals = data[1:-1].split(',')
        root = TreeNode(int(vals[0]))
        queue = deque([root])
        i = 1
        
        while queue and i < len(vals):
            node = queue.popleft()
            
            if i < len(vals) and vals[i] != "null":
                node.left = TreeNode(int(vals[i]))
                queue.append(node.left)
            i += 1
            
            if i < len(vals) and vals[i] != "null":
                node.right = TreeNode(int(vals[i]))
                queue.append(node.right)
            i += 1
        
        return root

# Usage
# Create a sample tree:     1
#                         /   \
#                        2     3
#                             / \
#                            4   5
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.right.left = TreeNode(4)
root.right.right = TreeNode(5)

serializer = BinaryTreeSerializer()
serialized = serializer.serialize(root)
print(f"Serialized: {serialized}")  # "1,2,null,null,3,4,null,null,5,null,null"

deserialized = serializer.deserialize(serialized)
print(f"Root value after deserialization: {deserialized.val}")  # 1
```

**Explanation:** Serialization converts a tree to a string format that can be stored or transmitted. Preorder traversal naturally handles the tree structure, while level-order provides a more intuitive representation. Both approaches have O(n) time and space complexity.

---

### 4. Implement a function to find the median of two sorted arrays.

**Answer:**
```python
def find_median_sorted_arrays(nums1, nums2):
    """
    Find median of two sorted arrays in O(log(min(m,n))) time.
    Uses binary search approach.
    """
    # Ensure nums1 is the smaller array
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    
    m, n = len(nums1), len(nums2)
    total = m + n
    half = total // 2
    
    left, right = 0, m
    
    while left <= right:
        i = (left + right) // 2  # Partition of nums1
        j = half - i             # Partition of nums2
        
        # Elements on the left side
        nums1_left = float('-inf') if i == 0 else nums1[i - 1]
        nums2_left = float('-inf') if j == 0 else nums2[j - 1]
        
        # Elements on the right side
        nums1_right = float('inf') if i == m else nums1[i]
        nums2_right = float('inf') if j == n else nums2[j]
        
        # Check if partition is correct
        if nums1_left <= nums2_right and nums2_left <= nums1_right:
            # Found correct partition
            if total % 2 == 0:
                # Even number of elements
                return (max(nums1_left, nums2_left) + min(nums1_right, nums2_right)) / 2
            else:
                # Odd number of elements
                return min(nums1_right, nums2_right)
        elif nums1_left > nums2_right:
            # Too many elements from nums1, reduce i
            right = i - 1
        else:
            # Too few elements from nums1, increase i
            left = i + 1
    
    return -1  # Should never reach here

# Alternative O(m+n) solution for comparison
def find_median_sorted_arrays_simple(nums1, nums2):
    """Simple merge approach - O(m+n) time, O(m+n) space."""
    merged = []
    i = j = 0
    
    # Merge arrays
    while i < len(nums1) and j < len(nums2):
        if nums1[i] <= nums2[j]:
            merged.append(nums1[i])
            i += 1
        else:
            merged.append(nums2[j])
            j += 1
    
    # Add remaining elements
    merged.extend(nums1[i:])
    merged.extend(nums2[j:])
    
    n = len(merged)
    if n % 2 == 0:
        return (merged[n // 2 - 1] + merged[n // 2]) / 2
    else:
        return merged[n // 2]

# Usage
nums1 = [1, 3]
nums2 = [2]
print(find_median_sorted_arrays(nums1, nums2))  # 2.0

nums1 = [1, 2]
nums2 = [3, 4]
print(find_median_sorted_arrays(nums1, nums2))  # 2.5
```

**Explanation:** The binary search solution achieves O(log(min(m,n))) by partitioning both arrays such that elements on the left are smaller than elements on the right. This is a classic example of applying binary search to solve optimization problems.

---

### 5. Implement a function to find all valid combinations of parentheses.

**Answer:**
```python
def generate_parentheses(n):
    """
    Generate all combinations of well-formed parentheses.
    Uses backtracking approach.
    """
    result = []
    
    def backtrack(current, open_count, close_count):
        # Base case: we've used all n pairs
        if len(current) == 2 * n:
            result.append(current)
            return
        
        # Add opening parenthesis if we haven't used all n
        if open_count < n:
            backtrack(current + "(", open_count + 1, close_count)
        
        # Add closing parenthesis if it won't make string invalid
        if close_count < open_count:
            backtrack(current + ")", open_count, close_count + 1)
    
    backtrack("", 0, 0)
    return result

# Alternative: Iterative approach using stack
def generate_parentheses_iterative(n):
    """Iterative solution using stack."""
    if n == 0:
        return [""]
    
    result = []
    stack = [("", 0, 0)]  # (current_string, open_count, close_count)
    
    while stack:
        current, open_count, close_count = stack.pop()
        
        if len(current) == 2 * n:
            result.append(current)
            continue
        
        if open_count < n:
            stack.append((current + "(", open_count + 1, close_count))
        
        if close_count < open_count:
            stack.append((current + ")", open_count, close_count + 1))
    
    return result

# Dynamic Programming approach
def generate_parentheses_dp(n):
    """
    DP solution: For each k, generate combinations by
    placing k pairs inside first pair and n-1-k pairs after.
    """
    if n == 0:
        return [""]
    
    # Memoization
    memo = {}
    
    def dp(num):
        if num in memo:
            return memo[num]
        
        if num == 0:
            return [""]
        
        result = []
        for k in range(num):
            # k pairs inside, num-1-k pairs after
            left_combinations = dp(k)
            right_combinations = dp(num - 1 - k)
            
            for left in left_combinations:
                for right in right_combinations:
                    result.append(f"({left}){right}")
        
        memo[num] = result
        return result
    
    return dp(n)

# Usage
n = 3
combinations = generate_parentheses(n)
print(f"Valid combinations for n={n}:")
for combo in combinations:
    print(combo)

# Output:
# ((()))
# (()())
# (())()
# ()(())
# ()()()
```

**Explanation:** This problem uses backtracking to explore all valid combinations. Key insight: at any point, we can add '(' if we haven't used all n pairs, and we can add ')' only if it doesn't exceed the number of '(' already used. Time complexity: O(4^n / √n) (Catalan number), Space complexity: O(4^n / √n).

---

## Tips for Interview Success

### 1. **Problem-Solving Approach**
- Always clarify the problem requirements
- Ask about edge cases and constraints
- Think about time and space complexity
- Start with a brute force solution, then optimize

### 2. **Communication**
- Explain your thought process out loud
- Walk through examples
- Discuss trade-offs between different approaches
- Ask questions when unclear

### 3. **Code Quality**
- Write clean, readable code
- Use meaningful variable names
- Handle edge cases
- Test your solution with examples

### 4. **Common Patterns to Know**
- Two pointers technique
- Sliding window
- Binary search
- Backtracking
- Dynamic programming
- Hash maps for O(1) lookups
- Breadth-first search (BFS) and Depth-first search (DFS)

### 5. **Time Complexity Analysis**
- **O(1)**: Constant time
- **O(log n)**: Logarithmic (binary search)
- **O(n)**: Linear (single loop)
- **O(n log n)**: Linearithmic (sorting)
- **O(n²)**: Quadratic (nested loops)
- **O(2^n)**: Exponential (recursive solutions)

Good luck with your interviews! Practice these problems and understand the underlying patterns and techniques.