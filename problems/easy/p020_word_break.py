"""
Task 20: Word Break

Given a string s and a list of words word_dict, return True if s can be segmented into a space-separated sequence of one or more dictionary words.

Example:
    word_break(s="leetcode", word_dict=["leet", "code"]) -> True
    word_break(s="applepenapple", word_dict=["apple", "pen"]) -> True
    word_break(s="catsandog", word_dict=["cats", "dog", "sand", "and", "cat"]) -> False

Args:
    s (str): The input string (0-indexed)
    word_dict (list[str]): List of words (0-indexed)

Returns:
    bool: True if s can be segmented, False otherwise
"""

def word_break(s: str, word_dict: list[str]) -> bool:
    """
    Word Break.

    Args:
        s (str): The input string (0-indexed)
        word_dict (list[str]): List of words (0-indexed)

    Returns:
        bool: True if s can be segmented, False otherwise
    """
    word_set = set(word_dict)
    n = len(s)
    memo = {}

    def dfs(start):
        if start == n:
            return True

        if start in memo:
            return memo[start]
        
        # try every possibe combination
        for end in range(start+1, n+1):
            #if prefix is a word and suffix can be segmented, return True
            if s[start:end] in word_set and dfs(end):
                memo[start] = True
                return True
        memo[start] = False
        return False

    return dfs(0)
