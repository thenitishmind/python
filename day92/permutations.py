"""
Day 92: Permutations
Program: Generate all permutations using backtracking
"""

def permute(nums):
    result = []
    
    def backtrack(path):
        if len(path) == len(nums):
            result.append(path[:])
            return
        
        for num in nums:
            if num not in path:
                path.append(num)
                backtrack(path)
                path.pop()
    
    backtrack([])
    return result

if __name__ == "__main__":
    nums = [1, 2, 3]
    print(f"Permutations: {permute(nums)}")

