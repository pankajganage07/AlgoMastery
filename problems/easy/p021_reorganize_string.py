"""
Task 21: Reorganize String

Given a string s, rearrange the characters so that no two adjacent characters are the same. If possible, return any valid rearrangement, otherwise return an empty string.

Example:
    reorganize_string(s="aab") -> "aba"
    reorganize_string(s="aaab") -> ""

Args:
    s (str): The input string (0-indexed)

Returns:
    str: A valid rearrangement or empty string if not possible
"""
from collections import Counter
import heapq
def reorganize_string(s: str) -> str:
    """
    Reorganize String.

    Args:
        s (str): The input string (0-indexed)

    Returns:
        str: A valid rearrangement or empty string if not possible
    """
    ans = []

    # max heap using negative numbers
    freq = [[-fre, char] for char, fre in Counter(s).items()]
    heapq.heapify(freq)

    while freq:
        temp = heapq.heappop(freq)

        if len(ans) == 0 or temp[1] != ans[-1]:
            # case where u can add temp to answer
            ans.append(temp[1])
            temp[0] += 1
            if temp[0] < 0:
                heapq.heappush(freq, temp)
        else:
            if not freq:
                return ""

            another = heapq.heappop(freq)
            ans.append(another[1])
            another[0] += 1
            if another[0] < 0:
                heapq.heappush(freq, another)
            heapq.heappush(freq, temp)
    return "".join(ans)
