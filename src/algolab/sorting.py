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
    sorted_values = values.copy()
    for index in range(1, len(values)):
        element = sorted_values[index]
        while index > 0 and element < sorted_values[index - 1]:
            sorted_values[index] = sorted_values[index - 1]
            sorted_values[index - 1] = element
            index -= 1
    return sorted_values


def _swap(values: list[int], parent: int, child: int) -> None:
    """Поменять местами элементы списка с индексами i и j."""
    values[parent], values[child] = values[child], values[parent]


def _sift_down(values: list[int], start: int, heap_size: int) -> None:
    parent = start
    while True:
        left_child = 2 * parent + 1
        if left_child >= heap_size:
            return
        right_child = left_child + 1
        larger_child = left_child
        if right_child < heap_size and values[right_child] > values[left_child]:
            larger_child = right_child
        if values[parent] >= values[larger_child]:
            return
        _swap(values, parent, larger_child)
        parent = larger_child


def heap_sort(values: list[int]) -> list[int]:
    """Вернуть новый список, отсортированный по возрастанию."""
    _validate_values(values)
    sorted_values = values.copy()
    size = len(sorted_values)

    for start in range(size // 2 - 1, -1, -1):
        _sift_down(sorted_values, start, size)

    for end in range(size - 1, 0, -1):
        _swap(sorted_values, 0, end)
        _sift_down(sorted_values, 0, end)

    return sorted_values
