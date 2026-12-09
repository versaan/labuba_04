import csv

from collections.abc import Callable
from pathlib import Path
from statistics import median
from time import perf_counter

from algolab.datasets import DATASET_KINDS
from algolab.datasets import generate_dataset
from algolab.errors import BenchmarkConfigError
from algolab.errors import InvalidInputTypeError
from algolab.sorting import heap_sort
from algolab.sorting import insertion_sort

DEFAULT_SIZES = (100, 1_000, 10_000)
QUICK_SIZES = (10, 30, 100)


def _median_seconds(sort: Callable[[list[int]], list[int]], original: list[int], repeats: int) -> float:
    times = []
    for _ in range(repeats):
        sample = original.copy()
        start = perf_counter()
        sort(sample)
        times.append(perf_counter() - start)
    return median(times)


def run_benchmark(
    output: Path = Path("benchmark.csv"),
    sizes: tuple[int, ...] = DEFAULT_SIZES,
    repeats: int = 5,
    seed: int = 42,
) -> Path:
    """Сравнить обе сортировки и записать в CSV медиану времени в секундах."""
    if type(repeats) is not int:
        raise InvalidInputTypeError(f"Число повторов должно быть целым. Получен тип {type(repeats).__name__}.")
    if repeats < 5:
        raise BenchmarkConfigError(f"Задано {repeats}.")

    algorithms = {"insertion_sort": insertion_sort, "heap_sort": heap_sort}
    rows: list[tuple[str, str, int, float]] = []
    for size in sizes:
        for kind in DATASET_KINDS:
            original = generate_dataset(kind, size, seed)
            for name, sort in algorithms.items():
                seconds = _median_seconds(sort, original, repeats)
                rows.append((name, kind, size, seconds))

    # Открываем файл после замеров, чтобы при незавершённой сортировке сохранить предыдущий результат.
    with output.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("algorithm", "dataset", "size", "median_seconds"))
        writer.writerows(rows)
    return output
