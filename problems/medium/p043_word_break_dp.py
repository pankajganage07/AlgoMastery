"""
Task 43: Word Break (DP)

Given a string s and a list of words word_dict, return True if s can be segmented into a space-separated sequence of one or more dictionary words.

Example:
    word_break_dp(s="leetcode", word_dict=["leet", "code"]) -> True
    word_break_dp(s="applepenapple", word_dict=["apple", "pen"]) -> True
    word_break_dp(s="catsandog", word_dict=["cats", "dog", "sand", "and", "cat"]) -> False

Args:
    s (str): The input string (0-indexed)
    word_dict (list[str]): List of words (0-indexed)

Returns:
    bool: True if s can be segmented, False otherwise
"""

def word_break_dp(s: str, word_dict: list[str]) -> bool:
    """
    Word Break (DP).

    Args:
        s (str): The input string (0-indexed)
        word_dict (list[str]): List of words (0-indexed)

    Returns:
        bool: True if s can be segmented, False otherwise
    """
    memo = {}
        
    def utility(s, wordDict):
        nonlocal memo

        if not s:
            return True
        
        if s in memo:
            return memo[s]
        
        for i in range(0, len(s)):
            temp = s[0:i+1]
            if temp in wordDict and utility(s[i+1:], wordDict):
                memo[s] = True
                return True
        memo[s] = False
        return False
    
    return utility(s, word_dict)