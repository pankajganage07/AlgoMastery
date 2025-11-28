"""
Task 48: Candy

There are n children standing in a line. Each child is assigned a rating value. You are giving candies to children subject to the following requirements:
- Each child must have at least one candy.
- Children with a higher rating get more candies than their neighbors.

Given ratings, return the minimum number of candies you must give.

Example:
    candy(ratings=[1,0,2]) -> 5
    candy(ratings=[1,2,2]) -> 4

Args:
    ratings (list[int]): List of ratings (0-indexed)

Returns:
    int: Minimum number of candies required
"""


def candy(ratings: list[int]) -> int:
    """
    Candy.

    Args:
        ratings (list[int]): List of ratings (0-indexed)

    Returns:
        int: Minimum number of candies required
    """
    ans = [1] * len(ratings)

    # left to right pass
    for i in range(1, len(ratings)):
        if ratings[i] > ratings[i - 1]:
            ans[i] = ans[i - 1] + 1

    # right to left pass
    for i in range(len(ratings) - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            ans[i] = max(ans[i], ans[i + 1] + 1)

    return sum(ans)
