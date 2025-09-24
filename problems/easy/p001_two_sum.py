"""
Task 1: Two Sum

Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
You may assume that each input would have exactly one solution, and you may not use the same element twice.
Return the answer as a list of indices (0-indexed).

Example:
    two_sum(nums=[2,7,11,15], target=9) -> [0,1]
    two_sum(nums=[3,2,4], target=6) -> [1,2]

Args:
    nums (list[int]): List of integers (0-indexed)
    target (int): Target sum

Returns:
    list[int]: Indices of the two numbers
"""

def two_sum(nums: list[int], target: int) -> list[int]:
    """
    Two Sum.

    Args:
        nums (list[int]): List of integers (0-indexed)
        target (int): Target sum

    Returns:
        list[int]: Indices of the two numbers
    """
    #approach using extra space
    mapping = {}
    for i in range(len(nums)):
        req = target - nums[i]
        if req in mapping:
            return [mapping[req], i]
        mapping[nums[i]] = i
    return [-1,-1]