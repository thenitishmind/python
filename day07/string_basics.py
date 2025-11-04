"""
Day 07: String Basics
Program: Basic string operations and manipulations
"""

def string_operations():
    s = "Hello World"
    
    # String length
    print(f"Length: {len(s)}")
    
    # Access characters
    print(f"First char: {s[0]}")
    print(f"Last char: {s[-1]}")
    
    # String slicing
    print(f"Substring [0:5]: {s[0:5]}")
    print(f"Reverse: {s[::-1]}")
    
    # String methods
    print(f"Uppercase: {s.upper()}")
    print(f"Lowercase: {s.lower()}")
    print(f"Split: {s.split()}")
    print(f"Replace: {s.replace('World', 'Python')}")

if __name__ == "__main__":
    string_operations()

