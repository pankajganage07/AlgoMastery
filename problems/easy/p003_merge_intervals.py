"""
Task 3: Merge Intervals

Given a list of intervals where intervals[i] = [start_i, end_i], merge all overlapping intervals and return a list of the merged intervals (0-indexed).

Example:
    merge_intervals(intervals=[[1,3],[2,6],[8,10],[15,18]]) -> [[1,6],[8,10],[15,18]]
    merge_intervals(intervals=[[1,4],[4,5]]) -> [[1,5]]

Args:
    intervals (list[list[int]]): List of intervals (0-indexed)

Returns:
    list[list[int]]: Merged intervals
"""


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """
    Merge Intervals.

    Args:
        intervals (list[list[int]]): List of intervals (0-indexed)

    Returns:
        list[list[int]]: Merged intervals
    """
    ans = []
    intervals.sort()
    ans.append(intervals[0])
    for i in range(1, len(intervals)):
        if ans[-1][1] > intervals[i][0]:
            # combine them
            ans[-1][1] = max(ans[-1][1], intervals[i][1])
        else:
            # add interval to ans, as it dosent overlap
            ans.append(intervals[i])
    return ans
