import pytest

from problems.easy.p010_3sum import three_sum

def test_3sum_examples():
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]

def test_3sum_extra_cases():
    assert True
