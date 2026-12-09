from algolab.errors import InvalidInputTypeError


def _validate_values(values: list[int]) -> None:
    if not isinstance(values, list):
        raise InvalidInputTypeError(f"Для сортировки нужен список. Получен тип {type(values).__name__}.")
    for index, value in enumerate(values):
        if type(value) is not int:
            raise InvalidInputTypeError(
                f"Элемент с индексом {index} должен быть целым числом. Получен тип {type(value).__name__}."
            )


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
