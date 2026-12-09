from random import Random

from algolab.errors import DatasetError
from algolab.errors import InvalidInputTypeError

DATASET_KINDS = ("random", "sorted", "reverse", "nearly_sorted", "duplicates")


def generate_dataset(kind: str, size: int, seed: int | None = None) -> list[int]:
    """Составить список заданного вида. Параметр seed задаёт начальное состояние генератора."""
    if type(size) is not int:
        raise InvalidInputTypeError(f"Размер должен быть целым числом. Получен тип {type(size).__name__}.")
    if size < 0:
        raise DatasetError(f"Размер {size} меньше нуля.")

    rng = Random(seed)
    if kind == "random":
        return [rng.randint(-size, size) for _ in range(size)]
    if kind == "sorted":
        return list(range(size))
    if kind == "reverse":
        return list(range(size - 1, -1, -1))
    if kind == "nearly_sorted":
        values = list(range(size))
        if size >= 2:
            # В каждой выбранной паре меняем местами двух соседей.
            for pair in rng.sample(range(size // 2), max(1, size // 50)):
                left = 2 * pair
                values[left], values[left + 1] = values[left + 1], values[left]
        return values
    if kind == "duplicates":
        return [rng.randint(-2, 2) for _ in range(size)]
    raise DatasetError(f"Неизвестный вид {kind!r}. Доступны {', '.join(DATASET_KINDS)}.")
