"""
Day 84: Unique Paths
Program: Count paths from top-left to bottom-right (DP)
"""

def unique_paths(m, n):
    dp = [[1] * n for _ in range(m)]
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    
    return dp[m - 1][n - 1]

def unique_paths_optimized(m, n):
    dp = [1] * n
    
    for i in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]
    
    return dp[n - 1]

if __name__ == "__main__":
    m, n = 3, 7
    print(f"Unique paths: {unique_paths(m, n)}")

