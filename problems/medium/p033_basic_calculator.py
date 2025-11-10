"""
Task 33: Basic Calculator

Implement a basic calculator to evaluate a simple arithmetic expression string.
The expression string may contain integers, '+', '-', '(', ')', and empty spaces.
You may assume the expression is always valid and should return the result as an integer.

Example:
    basic_calculator("1 + 1") -> 2
    basic_calculator(" 2-1 + 2 ") -> 3
    basic_calculator("(1+(4+5+2)-3)+(6+8)") -> 23
"""

from typing import Any

def basic_calculator(s: str) -> int:
    """
    Evaluate a simple arithmetic expression string.

    Args:
        s (str): Input expression containing integers and '+', '-', '(', ')', spaces

    Returns:
        int: Result of the evaluated expression
    """
    num = 0
    sign = 1
    res = 0
    stack = []
    for i in range(len(s)): # iterate till last character
        c = s[i]
        if c.isdigit(): # process if there is digit
            num = num*10 + int(c) # for consecutive digits 98 => 9x10 + 8 = 98
        elif c in '-+': # check for - and +
            res += num*sign
            sign = -1 if c == '-' else 1
            num = 0
        elif c == '(':
            stack.append(res)
            stack.append(sign)
            res = 0
            sign = 1
        elif c == ')':
            res +=sign*num
            res *=stack.pop()
            res +=stack.pop()
            num = 0
    return res + num*sign
