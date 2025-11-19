"""
Task 42: Longest Increasing Subsequence

Given an array nums, return the length of the longest strictly increasing subsequence (0-indexed).

Example:
    longest_increasing_subsequence(nums=[10,9,2,5,3,7,101,18]) -> 4  # [2,3,7,101]
    longest_increasing_subsequence(nums=[0,1,0,3,2,3]) -> 4

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Length of the longest increasing subsequence
"""

def longest_increasing_subsequence(nums: list[int]) -> int:
    """
    Longest Increasing Subsequence.

    Args:
        nums (list[int]): List of integers (0-indexed)

    Returns:
        int: Length of the longest increasing subsequence
    """
    dp = [-1] * len(nums)
    ans = 0
    for i in range(0, len(nums)):
        ans = max(ans, utility(nums, i, dp))
    return ans+1

def utility(nums, idx, dp):
        # base condition
        if idx >= len(nums):
            return 0
        if dp[idx] != -1:
            return dp[idx]
        
        res = float('-inf')
        for i in range(idx+1, len(nums)):
            if nums[i] > nums[idx]:
                res = max(res, 1+utility(nums, i, dp))
        
        dp[idx] = res if res != float('-inf') else 0
        return dp[idx]
