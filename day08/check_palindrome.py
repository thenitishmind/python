"""
Day 08: Check Palindrome
Program: Check if a string is a palindrome
"""

def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def is_palindrome_two_pointers(s):
    s = s.lower().replace(" ", "")
    left = 0
    right = len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    
    return True

if __name__ == "__main__":
    test_cases = ["racecar", "A man a plan a canal Panama", "hello"]
    for s in test_cases:
        print(f"'{s}' is palindrome: {is_palindrome(s)}")

