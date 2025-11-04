"""
Day 38: First Unique Character
Program: Find first unique character in string
"""

def first_unique_char(s):
    from collections import Counter
    
    char_count = Counter(s)
    
    for i, char in enumerate(s):
        if char_count[char] == 1:
            return i
    
    return -1

if __name__ == "__main__":
    s = "leetcode"
    print(f"String: {s}")
    print(f"First unique character index: {first_unique_char(s)}")

