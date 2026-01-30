"""
Тесты устойчивости и обработки некорректных входных данных.
"""

import pytest
from app.compress_numbers import compress_numbers


def test_none_input():
    with pytest.raises(TypeError):
        compress_numbers(None)


def test_input_not_modified():
    data = [1, 1, 2]
    copy = data.copy()
    compress_numbers(data)
    assert data == copy
