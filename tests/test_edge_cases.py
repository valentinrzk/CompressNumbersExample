"""
Тесты граничных случаев (edge cases).
"""

from app.compress_numbers import compress_numbers


def test_alternating_values():
    data = [1, 2, 1, 2, 1, 2]
    assert compress_numbers(data) == data


def test_duplicates_at_end():
    assert compress_numbers([1, 2, 3, 3, 3]) == [1, 2, 3]


def test_duplicates_at_start():
    assert compress_numbers([9, 9, 9, 1, 2]) == [9, 1, 2]


def test_large_input():
    data = [1] * 100_000
    assert compress_numbers(data) == [1]
