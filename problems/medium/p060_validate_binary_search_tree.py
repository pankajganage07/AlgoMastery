"""
Task 60: Validate Binary Search Tree

Given the root of a binary tree, determine if it is a valid binary search tree (BST). A valid BST is defined as follows:
- The left subtree of a node contains only nodes with keys less than the node's key.
- The right subtree of a node contains only nodes with keys greater than the node's key.
- Both the left and right subtrees must also be binary search trees.

Example 1:
    Input: root = [2,1,3]
    Output: True

Example 2:
    Input: root = [5,1,4,null,null,3,6]
    Output: False

Args:
    root (list[Optional[int]]): Binary tree represented as a list (0-indexed, level order, None for missing nodes)

Returns:
    bool: True if the tree is a valid BST, False otherwise
"""


def validate_binary_search_tree(root: list[int]) -> bool:
    """
    Validate Binary Search Tree.

    Args:
        root (list[Optional[int]]): Binary tree represented as a list (0-indexed, level order, None for missing nodes)

    Returns:
        bool: True if the tree is a valid BST, False otherwise
    """

    def validate(idx: int, low: float, high: float) -> bool:
        if idx >= len(root) or root[idx] is None:
            return True

        if not (low < root[idx] < high):
            return False

        return validate(2 * idx + 1, low, root[idx]) and validate(
            2 * idx + 2, root[idx], high
        )

    return validate(0, float("-inf"), float("inf"))
