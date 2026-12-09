"""Исключения алгоритмического мини-пакета."""


class AlgoLabError(Exception):
    """Общая ошибка пакета algolab."""

    default_message = "Ошибка алгоритмического пакета."

    def __init__(self, detail: str = "") -> None:
        message = self.default_message
        if detail:
            message = f"{message} {detail}"
        super().__init__(message)


class InvalidInputTypeError(AlgoLabError, TypeError):
    """Аргумент или элемент списка имеет неподходящий тип."""

    default_message = "Неверный тип данных."


class InvalidIntegerError(AlgoLabError, ValueError):
    """Введённый текст не удалось преобразовать в целое число."""

    default_message = "Введите целое число."


class DatasetError(AlgoLabError, ValueError):
    """Недопустимый размер или неизвестный вид набора данных."""

    default_message = "Не удалось создать набор данных."


class BenchmarkConfigError(AlgoLabError, ValueError):
    """Недопустимые параметры замера."""

    default_message = "Для замера нужно хотя бы пять повторов."


class EmptyQueueError(AlgoLabError, IndexError):
    """В пустой очереди нет следующего элемента."""

    default_message = "Очередь пуста. Сначала добавьте элемент."
