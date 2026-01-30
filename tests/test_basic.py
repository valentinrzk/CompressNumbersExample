"""
Базовые юнит-тесты для функции compress_numbers.
"""

from app.compress_numbers import compress_numbers


def test_basic_duplicates():
    assert compress_numbers([1, 1, 2, 2, 3]) == [1, 2, 3]


def test_zero_duplicates():
    assert compress_numbers([0, 0, 1, 1, 0]) == [0, 1, 0]


def test_no_duplicates():
    assert compress_numbers([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_all_duplicates():
    assert compress_numbers([5, 5, 5, 5]) == [5]


def test_single_element():
    assert compress_numbers([42]) == [42]


def test_empty_list():
    assert compress_numbers([]) == []
