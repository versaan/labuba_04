from algolab.errors import EmptyQueueError
from algolab.errors import InvalidInputTypeError


class PriorityQueue[T]:
    """Меньшее число означает более высокий приоритет. При равенстве первым выходит добавленный раньше."""

    def __init__(self) -> None:
        """Создать пустую очередь."""
        self._items: list[tuple[int, T]] = []

    def push(self, value: T, priority: int) -> None:
        """Добавить значение с указанным приоритетом."""
        if type(priority) is not int:
            raise InvalidInputTypeError(f"Приоритет должен быть целым числом. Получен тип {type(priority).__name__}.")
        self._items.append((priority, value))

    def _next_index(self) -> int:
        """Найти индекс первого элемента с наименьшим числом приоритета."""
        if not self:
            raise EmptyQueueError()

        best_index = 0
        for index in range(1, len(self._items)):
            if self._items[index][0] < self._items[best_index][0]:
                best_index = index
        return best_index

    def pop(self) -> T:
        """Извлечь следующее значение. Для пустой очереди вызвать EmptyQueueError."""
        index = self._next_index()
        _, value = self._items.pop(index)
        return value

    def peek(self) -> T:
        """Показать следующее значение без удаления. Для пустой очереди вызвать EmptyQueueError."""
        index = self._next_index()
        _, value = self._items[index]
        return value

    def __len__(self) -> int:
        """Вернуть количество элементов."""
        return len(self._items)

    def __bool__(self) -> bool:
        """Проверить, есть ли элементы в очереди."""
        return bool(self._items)
