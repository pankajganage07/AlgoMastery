"""
Task 27: LFU Cache

Design and implement a data structure for Least Frequently Used (LFU) cache.
It should support the following operations: get(key) and put(key, value).
The cache must remove the least frequently used item when capacity is reached.
If multiple keys have the same usage frequency, remove the least recently used one.

Example:
    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.get(1)       -> 1
    cache.put(3, 3)    # evicts key 2
    cache.get(2)       -> -1
    cache.get(3)       -> 3
"""

from typing import Any
from collections import defaultdict

class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
        self.freq = 1

class Dll:
    def __init__(self):
        self.head = ListNode(0,0)
        self.tail = ListNode(0,0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def insert_head(self, node):
        node.prev = self.head
        node.next = self.head.next

        self.head.next.prev = node
        self.head.next = node
        self.size += 1
    
    def remove_node(self, node):
        node.next.prev = node.prev
        node.prev.next = node.next
        self.size -= 1

    def remove_tail(self):
        tail = self.tail.prev
        self.remove_node(tail)
        return tail


class LFUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.freq_table = defaultdict(Dll)
        self.cap = capacity
        self.min_freq = 0
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        return self.update_cache(key, self.cache[key].val)
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.update_cache(key, value)
        else:
            if len(self.cache) == self.cap:
                prev_tail = self.freq_table[self.min_freq].remove_tail()
                del self.cache[prev_tail.key]
            node = ListNode(key, value)
            self.freq_table[1].insert_head(node)
            self.cache[key] = node
            self.min_freq = 1

    def update_cache(self, key, value):
        node = self.cache[key]
        node.val = value
        prev_freq = node.freq
        node.freq += 1
        self.freq_table[prev_freq].remove_node(node)
        self.freq_table[node.freq].insert_head(node)
        if prev_freq == self.min_freq and self.freq_table[prev_freq].size == 0:
            self.min_freq += 1
        return node.val



        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
