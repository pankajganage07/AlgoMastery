"""
Task 28: Reverse Linked List

Problem statement:
Given head as input, implement a function that solves the problem as described.

Important: specify indexing in examples when relevant (0-indexed unless noted).

Examples:
    reverse_linked_list(head=[1,2,3,4,5] (0-indexed list to create linked list)) -> [5,4,3,2,1]

"""
class ListNode():
    def __init__(self, val, next=None):
        self.val = val
        self.next = next
    
class LinkedList():
    def __init__(self):
        self.head = None
        self.tail = None

def reverse_linked_list(head: list[int]) -> list[int]:  # return as list representation for stub:
    """
    Reverse Linked List.

    Args:
        head: list[int]: type

    Returns:
        list[int]  # return as list representation for stub: description
    """
    # create a linked list out of given list
    simple_list = head
    ll = LinkedList()
    for num in simple_list:
        temp_node = ListNode(num)
        if ll.tail:
            ll.tail.next = temp_node
            ll.tail = temp_node
        else:
            ll.head = temp_node
            ll.tail = temp_node
        
    # reverse the given linked list
    prev = None
    curr = ll.head
    while curr:
        temp = curr.next
        curr.next = prev
        prev = curr
        curr = temp
    
    temporary = ll.head
    ll.head = prev
    ll.tail = temporary

    # return the list representaion
    curr = ll.head
    ans = []
    while curr:
        ans.append(curr.val)
        curr = curr.next
    return ans

    


