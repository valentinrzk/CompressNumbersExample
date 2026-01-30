"""
Property-based тесты с использованием Hypothesis.

Проверяем общее свойство:
в результирующем списке не должно быть подряд идущих одинаковых элементов.
"""

from hypothesis import given
from hypothesis.strategies import lists, integers
from app.compress_numbers import compress_numbers


@given(lists(integers()))
def test_no_consecutive_duplicates_property(data):
    result = compress_numbers(data)
    for i in range(1, len(result)):
        assert result[i] != result[i - 1]
