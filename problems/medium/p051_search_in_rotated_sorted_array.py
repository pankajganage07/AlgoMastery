"""
Task 51: Search in Rotated Sorted Array

Given an integer array nums sorted in ascending order (with distinct values) and an integer target, return the index of target if it is in nums, or -1 if it is not. The array nums may have been rotated at an unknown pivot index (0-indexed).

Example 1:
    Input: nums = [4,5,6,7,0,1,2], target = 0
    Output: 4

Example 2:
    Input: nums = [4,5,6,7,0,1,2], target = 3
    Output: -1

Example 3:
    Input: nums = [1], target = 0
    Output: -1

Args:
    nums (list[int]): Rotated sorted array (0-indexed)
    target (int): Target value

Returns:
    int: Index of target in nums, or -1 if not found
"""


def search_in_rotated_sorted_array(nums: list[int], target: int) -> int:
    """
    Search in Rotated Sorted Array.

    Args:
        nums (list[int]): Rotated sorted array (0-indexed)
        target (int): Target value

    Returns:
        int: Index of target in nums, or -1 if not found
    """
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        # if left part is sorted
        elif nums[left] <= nums[mid]:
            # if target lies within sorted part
            if target >= nums[left] and target < nums[mid]:
                right = mid - 1
            # it dosent lie within sorted part
            else:
                left = mid + 1
        # then rigth part is sorted
        else:
            # if target lies within sorted part
            if target >= nums[mid] and target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1
