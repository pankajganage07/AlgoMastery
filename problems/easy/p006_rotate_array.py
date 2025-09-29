"""
Task 6: Rotate Array

Given an array nums, rotate the array to the right by k steps (0-indexed).

Example:
    rotate_array(nums=[1,2,3,4,5,6,7], k=3) -> [5,6,7,1,2,3,4]
    rotate_array(nums=[-1,-100,3,99], k=2) -> [3,99,-1,-100]

Args:
    nums (list[int]): List of integers (0-indexed)
    k (int): Number of steps to rotate

Returns:
    list[int]: Rotated array
"""

def rotate_array(nums: list[int], k: int) -> list[int]:
    """
    Rotate Array.

    Args:
        nums (list[int]): List of integers (0-indexed)
        k (int): Number of steps to rotate

    Returns:
        list[int]: Rotated array
    """
    # # ==== Approach using Extra space ==== #
    # n = len(nums)
    # ans = [1] * len(nums)
    # for i in range(len(nums)):
    #     ans[(i+k)%n] = nums[i]
    # return ans

    # ==== Approach without using Extra space ==== #
    n = len(nums)
    k = k%n
    nums = nums[::-1]
    nums[0:k] = nums[0:k][::-1]
    nums[k:] = nums[k:][::-1]
    return nums