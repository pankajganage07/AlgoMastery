"""
Task 18: Decode String

Given an encoded string s, return its decoded string. The encoding rule is: k[encoded_string], where the encoded_string inside the square brackets is repeated exactly k times.

Example:
    decode_string(s="3[a2[c]]") -> "accaccacc"

Args:
    s (str): The encoded string (0-indexed)

Returns:
    str: The decoded string
"""
i = 0
def decode_string(s: str) -> str:
    global i
    """
    Decode String.

    Args:
        s (str): The encoded string (0-indexed)

    Returns:
        str: The decoded string
    """
    res, num = "", 0
    while i < len(s):
        c = s[i]
        if c.isdigit():
            num = num * 10 + int(c)
            i += 1
        elif c == '[':
            i += 1
            inner = decode_string(s)
            res += inner * num
            num = 0
        elif c == ']':
            i += 1
            return res
        else:
            res += c
            i += 1
    return res

