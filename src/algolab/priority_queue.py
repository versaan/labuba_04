from algolab.errors import EmptyQueueError
from algolab.errors import InvalidInputTypeError


class PriorityQueue[T]:
    """Меньшее число означает более высокий приоритет. При равенстве важен порядок добавления."""

    def __init__(self) -> None:
        """Создать пустую очередь."""
        # TODO: здесь я создам очередь.
        raise NotImplementedError

    def push(self, value: T, priority: int) -> None:
        """Добавить значение с указанным приоритетом."""
        if type(priority) is not int:
            raise InvalidInputTypeError(f"Приоритет должен быть целым числом. Получен тип {type(priority).__name__}.")
        # TODO: здесь я напишу добавление.
        raise NotImplementedError

    def pop(self) -> T:
        """Извлечь следующее значение. Для пустой очереди вызвать EmptyQueueError."""
        if not self:
            raise EmptyQueueError()
        # TODO: здесь я напишу извлечение.
        raise NotImplementedError

    def peek(self) -> T:
        """Показать следующее значение. Для пустой очереди вызвать EmptyQueueError."""
        if not self:
            raise EmptyQueueError()
        # TODO: здесь я напишу просмотр без удаления.
        raise NotImplementedError

    def __len__(self) -> int:
        """Вернуть количество элементов."""
        # TODO: здесь я верну длину очереди.
        raise NotImplementedError

    def __bool__(self) -> bool:
        """Проверить, есть ли элементы в очереди."""
        # TODO: здесь я проверю, есть ли элементы.
        raise NotImplementedError
