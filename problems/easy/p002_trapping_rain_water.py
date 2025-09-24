"""
Task 2: Trapping Rain Water

Given an array height representing elevation map, compute how much water it can trap after raining.

Example:
    trapping_rain_water(height=[0,1,0,2,1,0,1,3,2,1,2,1]) -> 6
    trapping_rain_water(height=[4,2,0,3,2,5]) -> 9

Args:
    height (list[int]): Elevation map (0-indexed)

Returns:
    int: Total units of trapped water
"""


def trapping_rain_water(height: list[int]) -> int:
    """
    Trapping Rain Water.

    Args:
        height (list[int]): Elevation map (0-indexed)

    Returns:
        int: Total units of trapped water
    """
    # ==== 1. Approach using Extra space ======
    # get max left for each element in array
    max_left = []
    maxi = 0
    for i in range(len(height)):
        max_left.append(maxi)
        maxi = max(maxi, height[i])

    # get max right for each element in array
    max_right = []
    maxi = 0
    for i in range(len(height) - 1, -1, -1):
        max_right.append(maxi)
        maxi = max(maxi, height[i])
    max_right.reverse()

    # process max_left and max_right to find trapped water
    ans = 0
    for i in range(len(height)):
        curr = min(max_left[i], max_right[i]) - height[i]
        if curr > 0:
            ans += curr
    return ans
