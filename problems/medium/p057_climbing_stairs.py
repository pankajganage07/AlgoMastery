"""
Task 57: Climbing Stairs

You are climbing a staircase. It takes n steps to reach the top (0-indexed). Each time you can climb either 1 or 2 steps. Return the number of distinct ways to climb to the top.

Example 1:
    Input: n = 2
    Output: 2

Example 2:
    Input: n = 3
    Output: 3

Args:
    n (int): Number of steps (0-indexed)

Returns:
    int: Number of distinct ways to climb to the top
"""


def climbing_stairs(n: int) -> int:
    """
    Climbing Stairs.

    Args:
        n (int): Number of steps (0-indexed)

    Returns:
        int: Number of distinct ways to climb to the top
    """
    if n < 3:
        return n
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1
