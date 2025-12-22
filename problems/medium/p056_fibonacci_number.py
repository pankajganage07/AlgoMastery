"""
Task 56: Fibonacci Number

Given n, return the nth Fibonacci number (0-indexed).

Example 1:
    Input: n = 5
    Output: 5

Example 2:
    Input: n = 0
    Output: 0

Example 3:
    Input: n = 1
    Output: 1

Args:
    n (int): Index (0-indexed)

Returns:
    int: Fibonacci number at index n
"""


def fibonacci_number(n: int) -> int:
    """
    Fibonacci Number.

    Args:
        n (int): Index (0-indexed)

    Returns:
        int: Fibonacci number at index n
    """
    if n <= 1:
        return n

    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1
