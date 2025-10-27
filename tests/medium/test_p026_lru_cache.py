# test_lru_cache.py
import pytest
from problems.medium.p026_lru_cache import LRUCache

def test_basic_put_get():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1        # returns 1
    cache.put(3, 3)                 # evicts key 2
    assert cache.get(2) == -1       # 2 was evicted
    cache.put(4, 4)                 # evicts key 1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4

def test_update_existing_moves_to_front():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)                 # update value for key 1 and move to front
    assert cache.get(1) == 10
    cache.put(3, 3)                  # should evict key 2 now
    assert cache.get(2) == -1
    assert cache.get(1) == 10
    assert cache.get(3) == 3


def test_eviction_order_complex():
    cache = LRUCache(3)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(3, 3)
    # access 1 and 2 so order becomes (most recent -> least): 2,1,3
    assert cache.get(1) == 1
    assert cache.get(2) == 2
    # add 4 -> evict least recently used (which is 3)
    cache.put(4, 4)
    assert cache.get(3) == -1
    # ensure others remain
    assert cache.get(1) == 1
    assert cache.get(2) == 2
    assert cache.get(4) == 4

def test_overwrite_value_and_size_consistency():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(2, 20)   # overwrite; size shouldn't grow
    assert cache.get(2) == 20
    cache.put(3, 3)    # should evict key 1
    assert cache.get(1) == -1
    assert cache.get(2) == 20
    assert cache.get(3) == 3

def test_many_operations_sequence():
    cache = LRUCache(2)
    cache.put(2, 1)
    cache.put(1, 1)
    assert cache.get(2) == 1
    cache.put(4, 1)
    assert cache.get(1) == -1
    assert cache.get(2) == 1
    cache.put(2, 2)
    assert cache.get(2) == 2
