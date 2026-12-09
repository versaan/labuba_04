from pathlib import Path

from algolab.benchmark import QUICK_SIZES
from algolab.benchmark import run_benchmark
from algolab.errors import AlgoLabError
from algolab.errors import InvalidIntegerError
from algolab.gcd import gcd_iterative
from algolab.gcd import gcd_recursive
from algolab.priority_queue import PriorityQueue
from algolab.sorting import heap_sort
from algolab.sorting import insertion_sort

MAIN_MENU = """
1 — НОД двух чисел
2 — Сортировка вставками
3 — Пирамидальная сортировка
4 — Очередь с приоритетом
5 — Сравнение сортировок
0 — Выход"""

QUEUE_MENU = """
1 — Добавить
2 — Извлечь
3 — Посмотреть следующий элемент
4 — Показать длину
0 — Вернуться в главное меню"""


def parse_integer(text: str) -> int:
    try:
        return int(text)
    except ValueError as error:
        raise InvalidIntegerError(f"Получено {text!r}.") from error


def read_numbers() -> list[int]:
    """Прочитать строку целых чисел. Пустая строка даёт пустой список."""
    return [parse_integer(part) for part in input("Числа через пробел: ").split()]


def queue_menu() -> None:
    queue: PriorityQueue[str] | None = None
    while True:
        print(QUEUE_MENU)
        choice = input("Действие с очередью: ").strip()
        if choice == "0":
            return
        if choice not in ("1", "2", "3", "4"):
            print("Введите номер от 0 до 4.")
            continue

        try:
            if queue is None:
                queue = PriorityQueue()
            if choice == "1":
                value = input("Значение: ")
                priority = parse_integer(input("Приоритет (целое число): "))
                queue.push(value, priority)
            elif choice == "2":
                print("Извлечено:", queue.pop())
            elif choice == "3":
                print("Следующее значение:", queue.peek())
            else:
                print("Длина:", len(queue))
        except AlgoLabError as error:
            print(error)
        except NotImplementedError:
            print("Эта операция очереди ещё не реализована.")


def benchmark_menu() -> None:
    mode = input("Режим замера (1 — полный, 2 — быстрый, Enter — полный): ").strip()
    if mode in ("", "1"):
        path = run_benchmark()
    elif mode == "2":
        path = run_benchmark(Path("benchmark_quick.csv"), sizes=QUICK_SIZES)
    else:
        print("Выберите режим 1 или 2.")
        return
    print("CSV сохранён:", path.resolve())


def main() -> None:
    while True:
        print(MAIN_MENU)
        choice = input("Пункт меню: ").strip()
        try:
            if choice == "0":
                return
            if choice == "1":
                numbers = read_numbers()
                if len(numbers) != 2:
                    print("Для НОД нужны ровно два числа.")
                    continue
                a, b = numbers
                print("НОД (цикл):", gcd_iterative(a, b))
                print("НОД (рекурсия):", gcd_recursive(a, b))
            elif choice == "2":
                print(insertion_sort(read_numbers()))
            elif choice == "3":
                print(heap_sort(read_numbers()))
            elif choice == "4":
                queue_menu()
            elif choice == "5":
                benchmark_menu()
            else:
                print("Введите номер от 0 до 5.")
        except AlgoLabError as error:
            print(error)
        except NotImplementedError:
            print("Сортировка ещё не реализована. Для замера нужны обе сортировки.")
        except RecursionError:
            print("Для этих чисел превышена допустимая глубина рекурсии.")
        except OSError as error:
            print(f"Ошибка при работе с файлом: {error}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nВыход.")
