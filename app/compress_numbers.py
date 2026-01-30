"""
Модуль compress_numbers

Содержит функцию compress_numbers, которая удаляет подряд идущие дубликаты
из последовательности чисел.

Пример:
    [1, 1, 2, 2, 3] -> [1, 2, 3]
    [0, 0, 1, 1, 0] -> [0, 1, 0]

Функция не изменяет входной список (pure function).
"""

def compress_numbers(numbers: list[int]) -> list[int]:
    """
    Удаляет подряд идущие дубликаты из списка чисел.

    :param numbers: Список целых чисел.
    :return: Новый список без подряд идущих дубликатов.

    Пример:
        >>> compress_numbers([1, 1, 2, 2, 3])
        [1, 2, 3]
    """
    if numbers is None:
        raise TypeError("Входное значение не должно быть None")

    if not numbers:
        return []

    result = [numbers[0]]
    for num in numbers[1:]:
        if num != result[-1]:
            result.append(num)

    return result
