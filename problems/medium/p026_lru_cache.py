"""
Task 26: LRU Cache

Design a data structure that follows the constraints of a Least Recently Used (LRU) cache. Implement the LRUCache class with the following methods:
- get(key): Return the value of the key if it exists, otherwise return -1.
- put(key, value): Update the value of the key if it exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity, evict the least recently used key.

Example:
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.get(1) -> 1
    cache.put(3, 3) # evicts key 2
    cache.get(2) -> -1
    cache.put(4, 4) # evicts key 1
    cache.get(1) -> -1
    cache.get(3) -> 3
    cache.get(4) -> 4

Args:
    capacity (int): Maximum number of keys in the cache (0-indexed)

Returns:
    class: LRUCache class with get and put methods
"""
class Dll:
    def __init__(self, k, val, next = None, prev = None):
        self.k = k
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:
    """
    LRU Cache.

    Args:
        capacity (int): Maximum number of keys in the cache (0-indexed)

    Methods:
        get(key: int) -> int
        put(key: int, value: int) -> None
    """
    def __init__(self, capacity: int):
        # TODO: implement
        self.hashtab = {}
        self.siz = 0
        self.cap = capacity

        # create a dll with dummy head and tail
        self.head = Dll(-1, -1)
        self.tail = Dll(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def _add_to_front(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        # TODO: implement
        if key in self.hashtab:
            node = self.hashtab[key]
            self._remove(node)
            self._add_to_front(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        # TODO: implement
        if key in self.hashtab:
            node = self.hashtab[key]
            node.val = value
            self._remove(node)
            self._add_to_front(node)
            return

        if self.siz >= self.cap:
            #remove lru present before dummy tail
            lru = self.tail.prev
            self._remove(lru)
            self.siz -= 1
            self.hashtab.pop(lru.k)
        
        # control here means you have capacity remaing
        self.siz += 1
        temp = Dll(key, value)
        self.hashtab[key] = temp
        self._add_to_front(temp)
