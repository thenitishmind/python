"""
Day 93: Combinations
Program: Generate all combinations of k elements
"""

def combine(n, k):
    result = []
    
    def backtrack(start, path):
        if len(path) == k:
            result.append(path[:])
            return
        
        for i in range(start, n + 1):
            path.append(i)
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(1, [])
    return result

if __name__ == "__main__":
    n, k = 4, 2
    print(f"Combinations of {k} from {n}: {combine(n, k)}")

