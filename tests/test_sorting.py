from collections.abc import Callable

import pytest

from algolab.errors import InvalidInputTypeError
from algolab.sorting import heap_sort
from algolab.sorting import insertion_sort


@pytest.mark.parametrize("sort", [insertion_sort, heap_sort])
@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([7], [7]),
        ([1, 2, 3], [1, 2, 3]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([2, 1, 2, 1], [1, 1, 2, 2]),
        ([-2, 0, -5, 3], [-5, -2, 0, 3]),
    ],
)
def test_sort(sort: Callable[[list[int]], list[int]], values: list[int], expected: list[int]) -> None:
    original = values.copy()
    result = sort(values)
    assert result == expected
    assert values == original
    assert result is not values


@pytest.mark.parametrize("sort", [insertion_sort, heap_sort])
@pytest.mark.parametrize("values", [(1, 2), "123", [1, "2"], [1.5], [True]])
def test_wrong_type(sort: Callable[[list[int]], list[int]], values: object) -> None:
    with pytest.raises(InvalidInputTypeError):
        sort(values)  # type: ignore[arg-type]


def test_error_points_to_invalid_element() -> None:
    with pytest.raises(InvalidInputTypeError, match="Элемент с индексом 1 должен быть целым числом. Получен тип str"):
        insertion_sort([10, "x"])  # type: ignore[list-item]
