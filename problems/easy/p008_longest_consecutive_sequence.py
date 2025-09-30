"""
Task 8: Longest Consecutive Sequence

Given nums, return the length of the longest consecutive elements sequence (0-indexed).

Example:
    longest_consecutive_sequence(nums=[100, 4, 200, 1, 3, 2]) -> 4  # The sequence is [1,2,3,4]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Length of the longest consecutive sequence
"""


def longest_consecutive_sequence(nums: list[int]) -> int:
    """
    Longest Consecutive Sequence.

    Args:
        nums (list[int]): List of integers (0-indexed)

    Returns:
        int: Length of the longest consecutive sequence
    """
    numsSet = set(nums)
    longest = 0
    for start in numsSet:
        if start - 1 not in numsSet:
            length = 0
            while (start + length) in numsSet:
                length += 1
                longest = max(longest, length)
    return longest
