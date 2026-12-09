import pytest

from algolab.errors import EmptyQueueError
from algolab.priority_queue import PriorityQueue


def test_priority_order() -> None:
    queue = PriorityQueue[str]()
    queue.push("письмо", 3)
    queue.push("звонок", -1)
    queue.push("встреча", 2)
    assert queue.pop() == "звонок"
    assert queue.pop() == "встреча"
    assert queue.pop() == "письмо"


def test_equal_priorities_keep_arrival_order() -> None:
    queue = PriorityQueue[str]()
    queue.push("Борис", 2)
    queue.push("Анна", 2)
    queue.push("Вера", 1)
    assert queue.pop() == "Вера"
    assert queue.pop() == "Борис"
    queue.push("Глеб", 2)
    assert queue.pop() == "Анна"
    assert queue.pop() == "Глеб"


def test_peek_does_not_remove() -> None:
    queue = PriorityQueue[int]()
    queue.push(80, 5)
    queue.push(90, 1)
    assert queue.peek() == 90
    assert queue.peek() == 90
    assert len(queue) == 2
    assert queue.pop() == 90
    assert queue.peek() == 80


def test_length_and_bool() -> None:
    queue = PriorityQueue[int]()
    assert len(queue) == 0
    assert not queue
    queue.push(0, 2)
    assert len(queue) == 1
    assert queue
    queue.pop()
    assert len(queue) == 0
    assert not queue


def test_empty_pop() -> None:
    queue = PriorityQueue[int]()
    with pytest.raises(EmptyQueueError):
        queue.pop()


def test_empty_peek() -> None:
    queue = PriorityQueue[int]()
    with pytest.raises(EmptyQueueError):
        queue.peek()
