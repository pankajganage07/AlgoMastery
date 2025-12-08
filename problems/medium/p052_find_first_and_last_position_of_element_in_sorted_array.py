"""
Task 52: Find First and Last Position of Element in Sorted Array

Given an array of integers nums sorted in ascending order (0-indexed), find the starting and ending position of a given target value. If target is not found, return [-1, -1].

Example 1:
    Input: nums = [5,7,7,8,8,10], target = 8
    Output: [3,4]

Example 2:
    Input: nums = [5,7,7,8,8,10], target = 6
    Output: [-1,-1]

Example 3:
    Input: nums = [], target = 0
    Output: [-1,-1]

Args:
    nums (list[int]): Sorted array (0-indexed)
    target (int): Target value

Returns:
    list[int]: [start_index, end_index] of target in nums, or [-1, -1] if not found
"""


def find_first_and_last_position_of_element_in_sorted_array(
    nums: list[int], target: int
) -> list[int]:
    """
    Find First and Last Position of Element in Sorted Array.

    Args:
        nums (list[int]): Sorted array (0-indexed)
        target (int): Target value

    Returns:
        list[int]: [start_index, end_index] of target in nums, or [-1, -1] if not found
    """
    ans = [-1, -1]

    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if target <= nums[mid]:
            right = mid - 1
        else:
            left = mid + 1
    if left < len(nums) and nums[left] == target:
        ans[0] = left

    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if target >= nums[mid]:
            left = mid + 1
        else:
            right = mid - 1
    if right >= 0 and nums[right] == target:
        ans[1] = right

    return ans
