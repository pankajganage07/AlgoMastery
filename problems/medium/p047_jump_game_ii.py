"""
Task 47: Jump Game II

Given an array nums, return the minimum number of jumps to reach the last index (0-indexed). Each element in nums represents your maximum jump length at that position.

Example:
    jump_game_ii(nums=[2,3,1,1,4]) -> 2
    jump_game_ii(nums=[2,3,0,1,4]) -> 2

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Minimum number of jumps to reach the last index
"""


def jump_game_ii(nums: list[int]) -> int:
    """
    Jump Game II.

    Args:
        nums (list[int]): List of integers (0-indexed)

    Returns:
        int: Minimum number of jumps to reach the last index
    """
    dp = [-1] * len(nums)
    return solve(nums, 0, dp)

    # # solution using tablulation
    # n = len(nums)
    # dp = [False] * n
    # dp[-1] = True

    # for i in range(n-1, -1, -1):
    #     max_jumps = nums[i]

    #     for j in range(1, max_jumps+1):
    #         if i+j < n and dp[i+j]:
    #             dp[i] = True
    #             break
    # return dp[0]


def solve(nums, curr_idx, dp):
    # base cond
    if curr_idx == len(nums) - 1:
        return 0
    if curr_idx >= len(nums):
        return float("inf")
    if dp[curr_idx] != -1:
        return dp[curr_idx]

    ans = float("inf")
    for i in range(1, nums[curr_idx] + 1):
        ans = min(ans, 1 + solve(nums, curr_idx + i, dp))

    dp[curr_idx] = ans
    return dp[curr_idx]
