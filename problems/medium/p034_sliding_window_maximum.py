"""
Task 34: Sliding Window Maximum

Given an integer array nums and a sliding window size k,
return an array of the maximum values in each sliding window of size k moving from left to right.

Example:
    sliding_window_maximum([1,3,-1,-3,5,3,6,7], 3) -> [3,3,5,5,6,7]
    sliding_window_maximum([1], 1) -> [1]
    sliding_window_maximum([1,-1], 1) -> [1,-1]
"""

from typing import Any, List
from collections import deque

def sliding_window_maximum(nums: List[int], k: int) -> List[int]:
    """
    Find maximum in each sliding window of size k.

    Args:
        nums (List[int]): Input array of integers
        k (int): Size of the sliding window

    Returns:
        List[int]: Maximums of each sliding window
    """
    res = []
    q = deque()

    for idx, num in enumerate(nums):
        # maintain deque in decending order
        while q and q[-1] < num:
            q.pop()
        q.append(num)

        # remove the element which is out of window
        if idx >= k and nums[idx-k] == q[0]:
            q.popleft()

        # append the max of current window to result
        if idx >= k-1:
            res.append(q[0])
    
    return res
