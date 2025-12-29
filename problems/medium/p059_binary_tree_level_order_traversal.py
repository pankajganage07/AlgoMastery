"""
Task 59: Binary Tree Level Order Traversal

Given the root of a binary tree, return the level order traversal of its nodes' values (0-indexed).

Example 1:
    Input: root = [3,9,20,null,null,15,7]
    Output: [[3],[9,20],[15,7]]

Example 2:
    Input: root = []
    Output: []

Args:
    root (list[Optional[int]]): Binary tree represented as a list (0-indexed, level order, None for missing nodes)

Returns:
    list[list[int]]: Level order traversal of node values
"""

from collections import deque


def binary_tree_level_order_traversal(root: list[int]) -> list[list[int]]:
    """
    Binary Tree Level Order Traversal.

    Args:
        root (list[Optional[int]]): Binary tree represented as a list (0-indexed, level order, None for missing nodes)

    Returns:
        list[list[int]]: Level order traversal of node values
    """
    if not root:
        return []

    res = []
    q = deque()
    q.append(0)

    while q:
        level = []
        level_size = len(q)
        for i in range(0, level_size):
            idx = q.popleft()

            if idx >= len(root) or root[idx] is None:
                continue

            level.append(root[idx])
            left = 2 * idx + 1
            right = 2 * idx + 2

            if left < len(root):
                q.append(left)
            if right < len(root):
                q.append(right)
        if level:
            res.append(level)

    return res
