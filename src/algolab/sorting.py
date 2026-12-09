from algolab.errors import InvalidInputTypeError


def _validate_values(values: list[int]) -> None:
    if not isinstance(values, list):
        raise InvalidInputTypeError("Для сортировки нужен список.")
    for value in values:
        if type(value) is not int:
            raise InvalidInputTypeError("Все элементы списка должны быть целыми числами.")


def insertion_sort(values: list[int]) -> list[int]:
    """Вернуть новый список, отсортированный по возрастанию."""
    _validate_values(values)
    # TODO: здесь я напишу сортировку вставками.
    raise NotImplementedError


def heap_sort(values: list[int]) -> list[int]:
    """Вернуть новый список, отсортированный по возрастанию."""
    _validate_values(values)
    # TODO: здесь я напишу пирамидальную сортировку.
    raise NotImplementedError
