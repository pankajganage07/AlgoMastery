"""
Task 50: Median of Two Sorted Arrays

Given two sorted arrays nums1 and nums2, return the median of the two sorted arrays (0-indexed).

Example:
    median_of_two_sorted_arrays(nums1=[1,3], nums2=[2]) -> 2.0
    median_of_two_sorted_arrays(nums1=[1,2], nums2=[3,4]) -> 2.5

Args:
    nums1 (list[int]): First sorted array (0-indexed)
    nums2 (list[int]): Second sorted array (0-indexed)

Returns:
    float: Median value
"""


def median_of_two_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """
    Median of Two Sorted Arrays.

    Args:
        nums1 (list[int]): First sorted array (0-indexed)
        nums2 (list[int]): Second sorted array (0-indexed)

    Returns:
        float: Median value
    """
    n1 = len(nums1)
    n2 = len(nums2)
    # indexs that I have to go to
    idx1 = (n1 + n2) // 2
    idx2 = (n1 + n2) // 2 - 1
    curr_idx = 0  # my curr idx
    # variables to store my answers
    ans1 = 0
    ans2 = 0

    # variables for each nums list
    i = 0
    j = 0

    # looping logic
    while i < n1 and j < n2:
        if nums1[i] <= nums2[j]:
            if idx1 == curr_idx:
                ans1 = nums1[i]
            if idx2 == curr_idx:
                ans2 = nums1[i]
            i += 1
        else:
            if idx1 == curr_idx:
                ans1 = nums2[j]
            if idx2 == curr_idx:
                ans2 = nums2[j]
            j += 1
        curr_idx += 1

    # nums1 remaing
    while i < n1:
        if idx1 == curr_idx:
            ans1 = nums1[i]
        if idx2 == curr_idx:
            ans2 = nums1[i]
        i += 1
        curr_idx += 1

    # nums2 remaning
    while j < n2:
        if idx1 == curr_idx:
            ans1 = nums2[j]
        if idx2 == curr_idx:
            ans2 = nums2[j]
        j += 1
        curr_idx += 1

    # if n1+n2 is odd return ans1
    if (n1 + n2) % 2:
        return ans1
    else:
        return (ans1 + ans2) / 2
