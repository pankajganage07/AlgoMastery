"""
Task 19: Valid Anagram

Given two strings s and t, return True if t is an anagram of s, and False otherwise.

Example:
    valid_anagram(s="anagram", t="nagaram") -> True
    valid_anagram(s="rat", t="car") -> False

Args:
    s (str): First string (0-indexed)
    t (str): Second string (0-indexed)

Returns:
    bool: True if t is an anagram of s, False otherwise
"""
from collections import Counter
def valid_anagram(s: str, t: str) -> bool:
    """
    Valid Anagram.

    Args:
        s (str): First string (0-indexed)
        t (str): Second string (0-indexed)

    Returns:
        bool: True if t is an anagram of s, False otherwise
    """
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)
