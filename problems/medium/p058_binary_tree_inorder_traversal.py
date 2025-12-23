"""
Task 58: Binary Tree Inorder Traversal

Given the root of a binary tree, return the inorder traversal of its nodes' values (0-indexed).

Example 1:
    Input: root = [1,null,2,3]
    Output: [1,3,2]

Example 2:
    Input: root = []
    Output: []

Args:
    root (list[Optional[int]]): Binary tree represented as a list (0-indexed, level order, None for missing nodes)

Returns:
    list[int]: Inorder traversal of node values
"""


def binary_tree_inorder_traversal(root: list[int]) -> list[int]:
    """
    Binary Tree Inorder Traversal.

    Args:
        root (list[Optional[int]]): Binary tree represented as a list (0-indexed, level order, None for missing nodes)

    Returns:
        list[int]: Inorder traversal of node values
    """
    ans = []

    def dfs(root):
        if not root:
            return
        dfs(root.left)
        ans.append(root.val)
        dfs(root.right)

    dfs(root)
    return ans
