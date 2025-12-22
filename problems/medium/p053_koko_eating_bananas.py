"""
Task 53: Koko Eating Bananas

Koko loves to eat bananas. There are n piles of bananas, the ith pile has piles[i] bananas. The guards have gone and will return in h hours. Koko can decide her bananas-per-hour eating speed of k. Each hour, she chooses some pile of bananas and eats k bananas from that pile. If the pile has less than k bananas, she eats all of them instead. Return the minimum integer k such that she can eat all the bananas within h hours.

Example 1:
    Input: piles = [3,6,7,11], h = 8
    Output: 4

Example 2:
    Input: piles = [30,11,23,4,20], h = 5
    Output: 30

Example 3:
    Input: piles = [30,11,23,4,20], h = 6
    Output: 23

Args:
    piles (list[int]): List of banana piles (0-indexed)
    h (int): Number of hours

Returns:
    int: Minimum eating speed k
"""

from math import ceil


def koko_eating_bananas(piles: list[int], h: int) -> int:
    """
    Koko Eating Bananas.

    Args:
        piles (list[int]): List of banana piles (0-indexed)
        h (int): Number of hours

    Returns:
        int: Minimum eating speed k
    """

    # helper function
    def hrs_req(k):
        total_hrs_req = 0
        for bananas in piles:
            total_hrs_req = total_hrs_req + ceil(bananas / k)
        return total_hrs_req

    # ========= Binary Search ========= #
    # =========== will need to do it left biased ========== #
    left = 1
    # get max value for binary search
    right = max(piles)
    while left <= right:
        k = (left + right) // 2
        total_hrs_req = hrs_req(k)

        if total_hrs_req <= h:
            # will need to increase total_hrs_req
            # ie will need to decrease k
            right = k - 1
        else:
            # will need to decrease total_hrs_req
            # ie will need to increase k
            left = k + 1
    return left
