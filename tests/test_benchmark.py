import csv

from pathlib import Path

import pytest

from algolab import benchmark
from algolab.datasets import DATASET_KINDS
from algolab.errors import BenchmarkConfigError
from algolab.errors import InvalidInputTypeError


def test_median_and_input_copies(monkeypatch: pytest.MonkeyPatch) -> None:
    original = [9, 2]

    def empty_list(values: list[int]) -> list[int]:
        assert values == [9, 2]
        assert values is not original
        values.clear()
        return values

    # Пять пар показаний часов дают длительности 4, 1, 9, 3 и 1 секунду.
    ticks = iter([10.0, 14.0, 20.0, 21.0, 30.0, 39.0, 40.0, 43.0, 50.0, 51.0])
    monkeypatch.setattr(benchmark, "perf_counter", lambda: next(ticks))
    assert benchmark._median_seconds(empty_list, original, 5) == 3.0
    assert original == [9, 2]


def test_benchmark_csv(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    first_inputs: list[list[int]] = []
    second_inputs: list[list[int]] = []

    def record_first(values: list[int]) -> list[int]:
        first_inputs.append(values)
        return values

    def record_second(values: list[int]) -> list[int]:
        second_inputs.append(values)
        return values

    monkeypatch.setattr(benchmark, "insertion_sort", record_first)
    monkeypatch.setattr(benchmark, "heap_sort", record_second)
    output = tmp_path / "benchmark.csv"
    sizes = (3, 6)
    assert benchmark.run_benchmark(output, sizes=sizes, seed=7) == output

    with output.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    expected = {
        (algorithm, kind, size)
        for algorithm in ("insertion_sort", "heap_sort")
        for kind in DATASET_KINDS
        for size in sizes
    }
    assert len(rows) == len(expected)
    assert {(row["algorithm"], row["dataset"], int(row["size"])) for row in rows} == expected
    assert all(float(row["median_seconds"]) >= 0 for row in rows)
    assert len(first_inputs) == 5 * len(DATASET_KINDS) * len(sizes)
    assert first_inputs == second_inputs


def test_too_few_repeats(tmp_path: Path) -> None:
    with pytest.raises(BenchmarkConfigError, match="Задано 4"):
        benchmark.run_benchmark(tmp_path / "benchmark.csv", sizes=(1,), repeats=4)


def test_unfinished_sort_preserves_csv(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def unfinished(values: list[int]) -> list[int]:
        raise NotImplementedError

    monkeypatch.setattr(benchmark, "insertion_sort", unfinished)
    output = tmp_path / "benchmark.csv"
    output.write_text("Предыдущий замер\n", encoding="utf-8")
    with pytest.raises(NotImplementedError):
        benchmark.run_benchmark(output, sizes=(1,))
    assert output.read_text(encoding="utf-8") == "Предыдущий замер\n"


def test_non_integer_repeats(tmp_path: Path) -> None:
    with pytest.raises(InvalidInputTypeError):
        benchmark.run_benchmark(tmp_path / "benchmark.csv", repeats=5.5)  # type: ignore[arg-type]
