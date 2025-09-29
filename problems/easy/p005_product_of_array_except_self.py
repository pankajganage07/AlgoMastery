"""
Task 5: Product of Array Except Self

Given an array nums, return an array output such that output[i] is equal to the product of all the elements of nums except nums[i].

Example:
    product_of_array_except_self(nums=[1,2,3,4]) -> [24,12,8,6]
    product_of_array_except_self(nums=[-1,1,0,-3,3]) -> [0,0,9,0,0]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    list[int]: Product of array except self
"""


def product_of_array_except_self(nums: list[int]) -> list[int]:
    """
    Product of Array Except Self.

    Args:
        nums (list[int]): List of integers (0-indexed)

    Returns:
        list[int]: Product of array except self
    """
    ans = [1] * len(nums)
    prefix = 1
    for i in range(len(nums)):
        ans[i] = prefix
        prefix *= nums[i]
    postfix = 1
    for i in range(len(nums) - 1, -1, -1):
        ans[i] = ans[i] * postfix
        postfix = postfix * nums[i]
    return ans
