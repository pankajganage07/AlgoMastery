"""
Task 44: Maximum Subarray (DP)

Given nums, return the largest sum of a contiguous subarray (0-indexed).

Example:
    maximum_subarray_dp(nums=[-2,1,-3,4,-1,2,1,-5,4]) -> 6  # [4,-1,2,1]
    maximum_subarray_dp(nums=[1]) -> 1

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Maximum subarray sum
"""

def maximum_subarray_dp(nums: list[int]) -> int:
    """
    Maximum Subarray (DP).

    Args:
        nums (list[int]): List of integers (0-indexed)

    Returns:
        int: Maximum subarray sum
    """
    sumi = 0
    maxiSum = float('-inf')
    for i in range(0, len(nums)):
        sumi += nums[i]
        maxiSum = max(sumi, maxiSum)
        if(sumi < 0): sumi = 0
    return maxiSum