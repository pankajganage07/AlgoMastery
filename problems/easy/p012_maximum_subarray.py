"""
Task 12: Maximum Subarray

Given nums, return the largest sum of a contiguous subarray (0-indexed).

Example:
    maximum_subarray(nums=[-2,1,-3,4,-1,2,1,-5,4]) -> 6  # [4,-1,2,1]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Maximum subarray sum
"""
import sys
def maximum_subarray(nums: list[int]) -> int:
    """
    Maximum Subarray.

    Args:
        nums (list[int]): List of integers (0-indexed)

    Returns:
        int: Maximum subarray sum
    """
    # solved using kadanes algorithm
    maxi = -sys.maxsize
    sumi = 0
    for num in nums:
        sumi += num
        maxi = max(sumi, maxi)
        if sumi < 0:
            sumi = 0
    return maxi
