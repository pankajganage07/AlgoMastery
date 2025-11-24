"""
Task 45: Edit Distance

Given two strings word1 and word2, return the minimum number of operations required to convert word1 to word2. Operations are insert, delete, or replace a character.

Example:
    edit_distance(word1="horse", word2="ros") -> 3
    edit_distance(word1="intention", word2="execution") -> 5

Args:
    word1 (str): First string (0-indexed)
    word2 (str): Second string (0-indexed)

Returns:
    int: Minimum number of operations
"""


def edit_distance(word1: str, word2: str) -> int:
    """
    Edit Distance.

    Args:
        word1 (str): First string (0-indexed)
        word2 (str): Second string (0-indexed)

    Returns:
        int: Minimum number of operations
    """
    dp = [[-1] * (len(word2) + 1) for _ in range(len(word1) + 1)]
    return solve(word1, word2, 0, 0, dp)


def solve(word1, word2, i, j, dp):
    # base condition
    if i == len(word1):
        return len(word2) - j

    if j == len(word2):
        return len(word1) - i

    if dp[i][j] != -1:
        return dp[i][j]

    ans = 0
    if word1[i] == word2[j]:
        dp[i][j] = solve(word1, word2, i + 1, j + 1, dp)
        return dp[i][j]
    else:
        # 3 avail options
        # 1. insert
        insrt_ans = 1 + solve(word1, word2, i, j + 1, dp)
        # 2. delete
        del_ans = 1 + solve(word1, word2, i + 1, j, dp)
        # 3. replace
        repl_ans = 1 + solve(word1, word2, i + 1, j + 1, dp)

        ans = min(insrt_ans, del_ans, repl_ans)

    dp[i][j] = ans
    return ans
