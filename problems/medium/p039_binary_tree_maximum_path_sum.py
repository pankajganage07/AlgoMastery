"""
Task 39: Binary Tree Maximum Path Sum

Given the root of a binary tree, return the maximum path sum. A path is any sequence of nodes from some starting node to any node in the tree along the parent-child connections. The path must contain at least one node and does not need to go through the root. Tree nodes are 0-indexed.

Example:
    binary_tree_maximum_path_sum(root=[1,2,3]) -> 6
    binary_tree_maximum_path_sum(root=[-10,9,20,None,None,15,7]) -> 42

Args:
    root (list[Optional[int]]): Binary tree represented as a list (0-indexed, level order, None for missing nodes)

Returns:
    int: Maximum path sum
"""
def binary_tree_maximum_path_sum(root: list[int]) -> int:
    """
    Binary Tree Maximum Path Sum.

    Args:
        root (list[Optional[int]]): Binary tree represented as a list (0-indexed, level order, None for missing nodes)

    Returns:
        int: Maximum path sum
    """
    if not root:
        return 0

    n = len(root)
    ans = float("-inf")

    def dfs(i: int) -> int:
        nonlocal ans
        if i >= n or root[i] is None:
            return 0

        val = root[i]
        left_idx = 2 * i + 1
        right_idx = 2 * i + 2

        left_gain = dfs(left_idx)
        right_gain = dfs(right_idx)

        path_through_i = val + max(0, left_gain) + max(0, right_gain)
        ans = max(ans, path_through_i)

        return val + max(0, left_gain, right_gain)

    dfs(0)
    return int(ans)

