"""
Day 39: Longest Substring Without Repeating Characters
Program: Find length of longest substring without repeating characters
"""

def longest_substring(s):
    char_map = {}
    start = max_length = 0
    
    for end, char in enumerate(s):
        if char in char_map and char_map[char] >= start:
            start = char_map[char] + 1
        
        char_map[char] = end
        max_length = max(max_length, end - start + 1)
    
    return max_length

if __name__ == "__main__":
    s = "abcabcbb"
    print(f"String: {s}")
    print(f"Longest substring length: {longest_substring(s)}")

