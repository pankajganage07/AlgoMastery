"""
Task 41: Coin Change

Given coins of different denominations and an amount, return the fewest number of coins needed to make up that amount. If that amount cannot be made up by any combination of the coins, return -1. Coins are 0-indexed.

Example:
    coin_change(coins=[1,2,5], amount=11) -> 3
    coin_change(coins=[2], amount=3) -> -1

Args:
    coins (list[int]): List of coin denominations (0-indexed)
    amount (int): Target amount

Returns:
    int: Fewest number of coins needed, or -1 if impossible
"""

def coin_change(coins: list[int], amount: int) -> int:
    """
    Coin Change.

    Args:
        coins (list[int]): List of coin denominations (0-indexed)
        amount (int): Target amount

    Returns:
        int: Fewest number of coins needed, or -1 if impossible
    """
    dp = [-1] * (amount+1)
    ans = solve_rec_memo(coins, amount, dp)
    return ans if ans != float('inf') else -1

def solve_rec_memo(coins, amount, dp):
        # base condition
        if amount == 0:
            return 0
        if amount < 0:
            return float('inf')
        
        if(dp[amount] != -1):
            return dp[amount]
        
        res = float('inf')
        for coin in coins:
            res = min(res, 1 + solve_rec_memo(coins, amount-coin,dp))
        
        dp[amount] = res
        return dp[amount]
