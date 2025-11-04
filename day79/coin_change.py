"""
Day 79: Coin Change
Program: Minimum coins needed to make amount (DP)
"""

def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1

if __name__ == "__main__":
    coins = [1, 3, 4]
    amount = 6
    print(f"Minimum coins for {amount}: {coin_change(coins, amount)}")

