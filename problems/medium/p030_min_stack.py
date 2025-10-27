"""
Task 30: Min Stack

Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.
Implement the MinStack class with the following operations:
- push(val): Push element val onto the stack.
- pop(): Remove the element on top of the stack.
- top(): Get the top element.
- get_min(): Retrieve the minimum element in the stack.

Example:
    stack = MinStack()
    stack.push(-2)
    stack.push(0)
    stack.push(-3)
    stack.get_min() -> -3
    stack.pop()
    stack.top() -> 0
    stack.get_min() -> -2
"""

from typing import Any
from collections import deque

class Node:
    def __init__(self, val, min_val):
        self.val = val
        self.min_val = min_val

class MinStack:

    def __init__(self):
        self.stk = deque()
        

    def push(self, val: int) -> None:
        prev_min = self.stk[-1].min_val if len(self.stk) else val
        prev_min = min(prev_min, val)
        node = Node(val, prev_min)
        self.stk.append(node)
        
    def pop(self) -> None:
        self.stk.pop()
        
    def top(self) -> int:
        return self.stk[-1].val
        
    def getMin(self) -> int:
        return self.stk[-1].min_val


def min_stack(args: Any) -> Any:
    """
    Min Stack placeholder.

    Args:
        args (Any): Input operations and values (list of operations or similar structure)

    Returns:
        Any: Outputs corresponding to top/get_min operations
    """
    # TODO: implement
    pass
