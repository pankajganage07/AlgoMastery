"""
Task 29: Valid Parentheses

Given a string s containing only '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.
An input string is valid if:
1. Open brackets are closed by the same type of brackets.
2. Open brackets are closed in the correct order.

Examples (0-indexed):
    valid_parentheses("()[]{}") -> True
    valid_parentheses("(]") -> False
    valid_parentheses("([{}])") -> True
"""
from collections import deque
def valid_parentheses(s: str) -> bool:
    """
    Check if parentheses in the string are valid.

    Args:
        s (str): Input string containing only '(', ')', '{', '}', '[' and ']'

    Returns:
        bool: True if the string is valid, False otherwise
    """
    stk = deque()
    opening = {'(', '[', '{'}
    bracket_mapping = {')':'(', ']':'[', '}':"{"}

    for ch in s:
        if ch in opening:
            stk.append(ch)
        else:
            temp_ch = stk.pop() if len(stk) else '0'
            if temp_ch != bracket_mapping[ch]:
                return False
    return False if len(stk) else True