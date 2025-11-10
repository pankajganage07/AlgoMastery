"""
Task 35: Number of Islands

Given a 2D grid map of '1's (land) and '0's (water),
count the number of islands. An island is surrounded by water and is formed by connecting adjacent lands
horizontally or vertically. You may assume all four edges of the grid are surrounded by water.

Example:
    number_of_islands([
        ["1","1","0","0","0"],
        ["1","1","0","0","0"],
        ["0","0","1","0","0"],
        ["0","0","0","1","1"]
    ]) -> 3

    number_of_islands([
        ["1","0","1","1","0","1","1"]
    ]) -> 3
"""

from typing import Any, List

def number_of_islands(grid: List[List[str]]) -> int:
    """
    Count the number of islands in a 2D grid.

    Args:
        grid (List[List[str]]): 2D grid of '1's (land) and '0's (water)

    Returns:
        int: Number of islands
    """
    ans = 0
    for i in range(0, len(grid)):
        for j in range(0, len(grid[0])):
            if grid[i][j] == '1':
                ans += 1
                mark_zeros(grid,i,j)
    return ans


def mark_zeros(grid, i, j):
        rows = len(grid)
        cols = len(grid[0])
        grid[i][j] = '0'

        # top
        if (i-1) >= 0 and grid[i-1][j] == '1':
            mark_zeros(grid, i-1, j)
        # right
        if (j+1) < cols and grid[i][j+1] == '1':
            mark_zeros(grid, i, j+1)
        # bottom
        if (i+1) < rows and grid[i+1][j] == '1':
            mark_zeros(grid, i+1, j)
        # left 
        if (j-1) >= 0 and grid[i][j-1] == '1':
            mark_zeros(grid, i, j-1)