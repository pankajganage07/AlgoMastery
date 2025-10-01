"""
Task 13: Next Permutation

Given nums, rearrange them into the lexicographically next greater permutation (0-indexed). If not possible, rearrange as the lowest possible order.

Example:
    next_permutation(nums=[1,2,3]) -> [1,3,2]
    next_permutation(nums=[3,2,1]) -> [1,2,3]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    list[int]: Next permutation
"""

def next_permutation(nums: list[int]) -> list[int]:
    """
    Next Permutation.

    Args:
        nums (list[int]): List of integers (0-indexed)

    Returns:
        list[int]: Next permutation
    """
    # find breaking point
    n = len(nums)
    bp = -1
    for i in range(n-1, 0, -1):
        if nums[i] > nums[i-1]:
            bp = i-1
            break
    if bp == -1:
        nums[:] = nums[:][::-1]
        return nums
    
    # find just greater element in right side of breaking point
    jge = -1
    for i in range(n-1, bp, -1):
        if nums[i] > nums[bp]:
            jge = i
            break
    
    # swap jge and bp
    nums[bp], nums[jge] = nums[jge], nums[bp]

    # reverse the list from bp+1 to end
    nums[bp+1:] = nums[bp+1:][::-1]
    return nums
