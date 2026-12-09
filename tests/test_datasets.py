import pytest

from algolab.datasets import DATASET_KINDS
from algolab.datasets import generate_dataset
from algolab.errors import DatasetError
from algolab.errors import InvalidInputTypeError


@pytest.mark.parametrize("kind", DATASET_KINDS)
@pytest.mark.parametrize("size", [0, 1, 100])
def test_size_and_type(kind: str, size: int) -> None:
    values = generate_dataset(kind, size, seed=10)
    assert len(values) == size
    assert all(type(value) is int for value in values)


@pytest.mark.parametrize("kind", DATASET_KINDS)
def test_reproducibility(kind: str) -> None:
    assert generate_dataset(kind, 150, seed=17) == generate_dataset(kind, 150, seed=17)


@pytest.mark.parametrize("kind", ["random", "nearly_sorted", "duplicates"])
def test_seed_changes_random_data(kind: str) -> None:
    assert generate_dataset(kind, 150, seed=17) != generate_dataset(kind, 150, seed=23)


def test_ordered_datasets() -> None:
    assert generate_dataset("sorted", 5) == [0, 1, 2, 3, 4]
    assert generate_dataset("reverse", 5) == [4, 3, 2, 1, 0]


def test_nearly_sorted() -> None:
    values = generate_dataset("nearly_sorted", 100, seed=42)
    assert sorted(values) == list(range(100))
    changed = sum(index != value for index, value in enumerate(values))
    assert 0 < changed <= 10


def test_many_duplicates() -> None:
    values = generate_dataset("duplicates", 100, seed=42)
    assert 1 < len(set(values)) <= 5


def test_unknown_kind() -> None:
    with pytest.raises(DatasetError, match="Неизвестный вид 'unknown'"):
        generate_dataset("unknown", 5)


def test_negative_size() -> None:
    with pytest.raises(DatasetError, match="Размер -1 меньше нуля"):
        generate_dataset("random", -1)


def test_non_integer_size() -> None:
    with pytest.raises(InvalidInputTypeError):
        generate_dataset("random", 1.5)  # type: ignore[arg-type]
