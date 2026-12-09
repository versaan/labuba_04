import pytest

from algolab.errors import AlgoLabError
from algolab.errors import BenchmarkConfigError
from algolab.errors import DatasetError
from algolab.errors import EmptyQueueError
from algolab.errors import InvalidInputTypeError


@pytest.mark.parametrize(
    ("error", "standard_error"),
    [
        (InvalidInputTypeError, TypeError),
        (DatasetError, ValueError),
        (BenchmarkConfigError, ValueError),
        (EmptyQueueError, IndexError),
    ],
)
def test_exception_contract(error: type[Exception], standard_error: type[Exception]) -> None:
    assert issubclass(error, AlgoLabError)
    assert issubclass(error, standard_error)
