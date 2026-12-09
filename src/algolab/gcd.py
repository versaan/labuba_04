from algolab.errors import InvalidInputTypeError


def _absolute_pair(a: int, b: int) -> tuple[int, int]:
    if type(a) is not int or type(b) is not int:
        raise InvalidInputTypeError("Для НОД нужны два целых числа.")
    return abs(a), abs(b)


def gcd_iterative(a: int, b: int) -> int:
    """Найти НОД двух целых чисел алгоритмом Евклида в цикле."""
    a, b = _absolute_pair(a, b)
    while b != 0:
        a, b = b, a % b
    return a


def gcd_recursive(a: int, b: int) -> int:
    """Найти НОД двух целых чисел рекурсивным алгоритмом Евклида."""
    a, b = _absolute_pair(a, b)
    if b == 0:
        return a
    return gcd_recursive(b, a % b)
