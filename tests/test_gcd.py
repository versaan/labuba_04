from collections.abc import Callable

import pytest

from algolab.errors import InvalidInputTypeError
from algolab.gcd import gcd_iterative
from algolab.gcd import gcd_recursive


@pytest.mark.parametrize("gcd", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(48, 18, 6), (7, 13, 1), (12, 12, 12), (0, 0, 0), (0, -9, 9), (-9, 0, 9), (-48, 18, 6), (-48, -18, 6)],
)
def test_gcd(gcd: Callable[[int, int], int], a: int, b: int, expected: int) -> None:
    assert gcd(a, b) == expected


@pytest.mark.parametrize("gcd", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize(("a", "b"), [("12", 6), (5, 2.5), (True, 1), (0, None)])
def test_wrong_type(gcd: Callable[[int, int], int], a: object, b: object) -> None:
    with pytest.raises(InvalidInputTypeError):
        gcd(a, b)  # type: ignore[arg-type]
