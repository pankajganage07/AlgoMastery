"""
Task 11: Spiral Matrix

Given a matrix, return all elements of the matrix in spiral order (0-indexed).

Example:
    spiral_matrix(matrix=[[1,2,3],[4,5,6],[7,8,9]]) -> [1,2,3,6,9,8,7,4,5]

Args:
    matrix (list[list[int]]): 2D matrix (0-indexed)

Returns:
    list[int]: Elements in spiral order
"""

def spiral_matrix(matrix: list[list[int]]) -> list[int]:
    """
    Spiral Matrix.

    Args:
        matrix (list[list[int]]): 2D matrix (0-indexed)

    Returns:
        list[int]: Elements in spiral order
    """
    row_start, row_end = 0, len(matrix)-1
    col_start, col_end = 0, len(matrix[0])-1
    total = len(matrix) * len(matrix[0])
    cnt = 0
    ans = []

    while (cnt < total):
        # traverse start row
        for i in range(col_start, col_end+1):
            ans.append(matrix[row_start][i])
            cnt += 1
        row_start += 1

        if cnt >= total: break

        # traverse end col
        for i in range(row_start, row_end+1):
            ans.append(matrix[i][col_end])
            cnt += 1
        col_end -= 1

        if cnt >= total: break

        # traverse end row
        for i in range(col_end, col_start-1, -1):
            ans.append(matrix[row_end][i])
            cnt += 1
        row_end -= 1

        if cnt >= total: break

        # traverse start col
        for i in range(row_end, row_start-1, -1):
            ans.append(matrix[i][col_start])
            cnt += 1
        col_start += 1

    return ans