"""
Task 17: Minimum Window Substring

Given two strings s and t, return the minimum window substring of s that contains all the characters of t (including duplicates). If there is no such substring, return an empty string.

Example:
    minimum_window_substring(s="ADOBECODEBANC", t="ABC") -> "BANC"

Args:
    s (str): The source string (0-indexed)
    t (str): The target string (0-indexed)

Returns:
    str: The minimum window substring containing all characters of t
"""

def minimum_window_substring(s: str, t: str) -> str:
    """
    Minimum Window Substring.

    Args:
        s (str): The source string (0-indexed)
        t (str): The target string (0-indexed)

    Returns:
        str: The minimum window substring containing all characters of t
    """
    # basic condition
    if len(s) < len(t):
        return ""

    countT = {}
    window = {}
    for ch in t:
        countT[ch] = 1 + countT.get(ch, 0)
    
    have = 0
    need = len(countT)

    res = [-1, -1]
    resLen = float("infinity")

    left = 0
    for right in range(len(s)):
        ch = s[right]
        window[ch] = 1 + window.get(ch, 0)

        if ch in countT and window[ch] == countT[ch]:
            have += 1

        while have == need:
            # update result
            if(right - left + 1) < resLen:
                res = [left, right]
                resLen = right - left + 1
            
            #pop from the left of window
            window[s[left]] -= 1
            if s[left] in countT and window[s[left]] < countT[s[left]]:
                have -= 1
            left += 1
    left, right = res
    return s[left:right+1] if resLen != float("infinity") else ""
