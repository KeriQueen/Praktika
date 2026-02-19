"""Кейс-задача №3: консольное приложение для ввода работников и отбора по стажу.

Адаптация под практику в ООО «БИЗМАТИКА-ДЕВЕЛОПМЕНТ».
Проект рассчитан на запуск в PyCharm или из консоли.
"""

from __future__ import annotations

from datetime import date
from typing import List

from worker import Worker


def _read_int(prompt: str, *, min_value: int | None = None, max_value: int | None = None) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if min_value is not None and value < min_value:
            print(f"Ошибка: число должно быть не меньше {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Ошибка: число должно быть не больше {max_value}.")
            continue
        return value


def _read_float(prompt: str, *, min_value: float | None = None) -> float:
    while True:
        raw = input(prompt).strip().replace(" ", "").replace(",", ".")
        try:
            value = float(raw)
        except ValueError:
            print("Ошибка: введите число (например 120000 или 120000.50).")
            continue
        if min_value is not None and value < min_value:
            print(f"Ошибка: число должно быть не меньше {min_value}.")
            continue
        return value


def _read_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ошибка: поле не должно быть пустым.")


def input_workers() -> List[Worker]:
    print("=== Ввод данных работников ===")
    n = _read_int("Сколько работников внести? ", min_value=1, max_value=200)

    workers: List[Worker] = []
    current_year = date.today().year

    for i in range(1, n + 1):
        print(f"\nРаботник #{i}")
        surname_init = _read_non_empty("  Фамилия и инициалы (пример: Иванов И.И.): ")
        position = _read_non_empty("  Должность (пример: Backend-разработчик): ")
        salary = _read_float("  Зарплата (руб/мес): ", min_value=0.0)
        hire_year = _read_int(f"  Год поступления на работу (1900..{current_year}): ", min_value=1900, max_value=current_year)

        worker = Worker.from_params(surname_init, position, salary, hire_year)
        workers.append(worker)

    return workers


def print_surnames_with_experience_more_than(workers: List[Worker], threshold_years: int) -> None:
    suitable = [w for w in workers if w.has_experience_more_than(threshold_years)]

    if not suitable:
        print("\nРаботников со стажем больше указанного значения не найдено.")
        return

    print(f"\nФамилии работников, чей стаж > {threshold_years} лет:")
    for w in suitable:
        print(f" - {w.surname_only()} ({w.experience_years()} лет)")


def main() -> None:
    print("ООО «БИЗМАТИКА-ДЕВЕЛОПМЕНТ» — Кейс-задача №3 (WORKER)")
    print("Программа: ввод работников и вывод фамилий по условию стажа.\n")

    workers = input_workers()

    print("\n=== Список внесённых работников ===")
    for w in workers:
        print(" -", w.display())

    threshold = _read_int("\nВведите значение стажа (лет), которое нужно превысить: ", min_value=0, max_value=100)
    print_surnames_with_experience_more_than(workers, threshold)


if __name__ == "__main__":
    main()
