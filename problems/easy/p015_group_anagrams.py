"""
Task 15: Group Anagrams

Given strs, group the anagrams together (0-indexed).

Example:
    group_anagrams(strs=["eat","tea","tan","ate","nat","bat"]) -> [["eat","tea","ate"],["tan","nat"],["bat"]]

Args:
    strs (list[str]): List of strings (0-indexed)

Returns:
    list[list[str]]: Grouped anagrams
"""
from collections import defaultdict

def group_anagrams(strs: list[str]) -> list[list[str]]:
    """
    Group Anagrams.

    Args:
        strs (list[str]): List of strings (0-indexed)

    Returns:
        list[list[str]]: Grouped anagrams
    """
    mapping = defaultdict(list)
    for ele in strs:
        key = tuple(sorted(ele))
        mapping[key].append(ele)
    return list(mapping.values())
