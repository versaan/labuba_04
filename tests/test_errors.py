import pytest

from algolab.errors import AlgoLabError
from algolab.errors import BenchmarkConfigError
from algolab.errors import DatasetError
from algolab.errors import EmptyQueueError
from algolab.errors import InvalidInputTypeError
from algolab.errors import InvalidIntegerError


@pytest.mark.parametrize(
    ("error", "standard_error"),
    [
        (InvalidInputTypeError, TypeError),
        (InvalidIntegerError, ValueError),
        (DatasetError, ValueError),
        (BenchmarkConfigError, ValueError),
        (EmptyQueueError, IndexError),
    ],
)
def test_exception_contract(error: type[Exception], standard_error: type[Exception]) -> None:
    assert issubclass(error, AlgoLabError)
    assert issubclass(error, standard_error)


def test_empty_queue_message() -> None:
    assert str(EmptyQueueError()) == "Очередь пуста. Сначала добавьте элемент."
