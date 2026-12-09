"""Исключения алгоритмического мини-пакета."""


class AlgoLabError(Exception):
    """Общая ошибка пакета algolab."""


class InvalidInputTypeError(AlgoLabError, TypeError):
    """Аргумент или элемент списка имеет неподходящий тип."""


class DatasetError(AlgoLabError, ValueError):
    """Недопустимый размер или неизвестный вид набора данных."""


class BenchmarkConfigError(AlgoLabError, ValueError):
    """Недопустимые параметры замера."""


class EmptyQueueError(AlgoLabError, IndexError):
    """В пустой очереди нет следующего элемента."""
