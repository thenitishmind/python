"""
Day 25: Valid Parentheses
Program: Check if parentheses string is valid
"""

def valid_parentheses(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in pairs.values():
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    
    return len(stack) == 0

if __name__ == "__main__":
    test_cases = ["()", "()[]{}", "(]", "([)]", "{[]}"]
    for s in test_cases:
        print(f"'{s}' is valid: {valid_parentheses(s)}")

