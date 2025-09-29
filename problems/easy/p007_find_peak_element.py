"""
Task 7: Find Peak Element

Given an array nums, find a peak element and return its index (0-indexed). A peak element is an element that is strictly greater than its neighbors.

Example:
    find_peak_element(nums=[1,2,3,1]) -> 2
    find_peak_element(nums=[1,2,1,3,5,6,4]) -> 5

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Index of a peak element
"""


def find_peak_element(nums: list[int]) -> int:
    """
    Find Peak Element.

    Args:
        nums (list[int]): List of integers (0-indexed)

    Returns:
        int: Index of a peak element
    """
    # # === O(n) time complexity === #
    # n = len(nums)
    # for i in range(n):
    #     left = nums[i-1] if i > 0 else float('-inf')
    #     right = nums[i+1] if i < n-1 else float('-inf')
    #     if nums[i] > left and nums[i] > right:
    #         return i

    # === log(n) time complexity === #
    l, r = 0, len(nums) - 1
    while l <= r:
        m = (l + r) // 2
        # left neighbour is greater
        if m > 0 and nums[m] < nums[m - 1]:
            r = m - 1
        # right neighbour is greater
        elif m < len(nums) - 1 and nums[m] < nums[m + 1]:
            l = m + 1
        else:
            return m
