"""
Task 16: Longest Palindromic Substring

Given s, return the longest palindromic substring in s (0-indexed).

Example:
    longest_palindromic_substring(s="babad") -> "bab"  # or "aba"
    longest_palindromic_substring(s="cbbd") -> "bb"

Args:
    s (str): Input string (0-indexed)

Returns:
    str: Longest palindromic substring
"""

def longest_palindromic_substring(s: str) -> str:
    """
    Longest Palindromic Substring.

    Args:
        s (str): Input string (0-indexed)

    Returns:
        str: Longest palindromic substring
    """
    res = ""
    res_len = 0
    for i in range(len(s)):
        # odd case
        l, r = i, i
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if res_len < r-l+1:
                res = s[l:r+1]
                res_len = r-l+1
            l -= 1
            r += 1
        
        # even case
        l, r = i, i+1
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if res_len < r-l+1:
                res = s[l:r+1]
                res_len = r-l+1
            l -= 1
            r += 1
    return res
