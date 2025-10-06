"""
Task 14: Longest Substring Without Repeating Characters

Given s, return the length of the longest substring without repeating characters (0-indexed).

Example:
    longest_substring_without_repeating_characters(s="abcabcbb") -> 3  # substring "abc"
    longest_substring_without_repeating_characters(s="bbbbb") -> 1

Args:
    s (str): Input string (0-indexed)

Returns:
    int: Length of longest substring without repeating characters
"""

def longest_substring_without_repeating_characters(s: str) -> int:
    """
    Longest Substring Without Repeating Characters.

    Args:
        s (str): Input string (0-indexed)

    Returns:
        int: Length of longest substring without repeating characters
    """
    last_seen = {}
    left = 0
    best = 0
    for i, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = i
        #window length
        if i-left+1 > best:
            best = i-left+1
    return best
