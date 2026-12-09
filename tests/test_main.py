import sys

from io import StringIO

import pytest

from algolab import __main__ as menu


def test_gcd_after_invalid_input(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(sys, "stdin", StringIO("9\n1\n12 x\n1\n12\n1\n-48 18\n0\n"))
    menu.main()
    output = capsys.readouterr().out
    assert "Введите номер от 0 до 5" in output
    assert "Введите целые числа" in output
    assert "нужны ровно два числа" in output
    assert "НОД (цикл): 6" in output
    assert "НОД (рекурсия): 6" in output


def test_unfinished_sort_returns_to_menu(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    def unfinished(values: list[int]) -> list[int]:
        raise NotImplementedError

    monkeypatch.setattr(menu, "heap_sort", unfinished)
    monkeypatch.setattr(sys, "stdin", StringIO("3\n2 1\n1\n25 10\n0\n"))
    menu.main()
    output = capsys.readouterr().out
    assert "ещё не реализована" in output
    assert "НОД (цикл): 5" in output


def test_queue_submenu_and_return(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(sys, "stdin", StringIO("4\n7\n0\n1\n0 0\n0\n"))
    menu.main()
    output = capsys.readouterr().out
    assert "Посмотреть следующий элемент" in output
    assert "Введите номер от 0 до 4" in output
    assert "НОД (цикл): 0" in output
