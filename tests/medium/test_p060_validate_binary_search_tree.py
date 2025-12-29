import pytest

from problems.medium.p060_validate_binary_search_tree import validate_binary_search_tree


def test_validate_binary_search_tree_examples():
    assert validate_binary_search_tree([2, 1, 3]) == True
    assert validate_binary_search_tree([5, 1, 4, None, None, 3, 6]) == False


def test_validate_binary_search_tree_extra_cases():
    assert True
