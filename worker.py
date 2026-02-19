"""Модуль с классом Worker (WORKER) для кейс-задачи №3.

Требования задания (адаптация под компанию ООО «БИЗМАТИКА-ДЕВЕЛОПМЕНТ»):
- поля: фамилия и инициалы, должность, зарплата, год поступления;
- конструктор по умолчанию, несколько конструкторов с параметрами, деструктор;
- методы изменения/отображения полей, и методики согласно заданию;
- хранение объектов: стандартный список list.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Any


class Worker:
    """Класс WORKER.

    В Python «конструктор по умолчанию» реализуется через __init__ со значениями по умолчанию.
    Дополнительные конструкторы — через @classmethod.
    """

    def __init__(
        self,
        surname_and_initials: str = "",
        position: str = "",
        salary: float = 0.0,
        hire_year: int = 0,
    ) -> None:
        self._surname_and_initials: str = ""
        self._position: str = ""
        self._salary: float = 0.0
        self._hire_year: int = 0

        # присваиваем через сеттеры, чтобы отработала валидация
        if surname_and_initials:
            self.surname_and_initials = surname_and_initials
        if position:
            self.position = position
        if salary:
            self.salary = salary
        if hire_year:
            self.hire_year = hire_year

    # --------- «деструктор» (в Python вызов не гарантирован, но требование задания выполняем) ----------
    def __del__(self) -> None:
        # Обычно здесь освобождают внешние ресурсы (файлы/соединения).
        # Для учебной задачи оставляем пустым.
        pass

    # -------------------- альтернативные «конструкторы» --------------------
    @classmethod
    def from_params(
        cls, surname_and_initials: str, position: str, salary: float, hire_year: int
    ) -> "Worker":
        """Конструктор с параметрами (явный)."""
        return cls(surname_and_initials, position, salary, hire_year)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Worker":
        """Конструктор из словаря."""
        return cls(
            surname_and_initials=str(data.get("surname_and_initials", "")).strip(),
            position=str(data.get("position", "")).strip(),
            salary=float(data.get("salary", 0.0)),
            hire_year=int(data.get("hire_year", 0)),
        )

    @classmethod
    def from_csv_line(cls, line: str, sep: str = ";") -> "Worker":
        """Конструктор из строки вида: 'Иванов И.И.;Backend-разработчик;120000;2021'."""
        parts = [p.strip() for p in line.split(sep)]
        if len(parts) != 4:
            raise ValueError(
                f"Ожидалось 4 поля через '{sep}', получено {len(parts)}: {line!r}"
            )
        surname_and_initials, position, salary_str, year_str = parts
        return cls.from_params(
            surname_and_initials=surname_and_initials,
            position=position,
            salary=float(salary_str.replace(" ", "").replace(",", ".")),
            hire_year=int(year_str),
        )

    # -------------------- свойства (инкапсуляция) --------------------
    @property
    def surname_and_initials(self) -> str:
        return self._surname_and_initials

    @surname_and_initials.setter
    def surname_and_initials(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Фамилия и инициалы не должны быть пустыми.")
        self._surname_and_initials = value

    @property
    def position(self) -> str:
        return self._position

    @position.setter
    def position(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Должность не должна быть пустой.")
        self._position = value

    @property
    def salary(self) -> float:
        return self._salary

    @salary.setter
    def salary(self, value: float) -> None:
        try:
            v = float(value)
        except Exception as e:
            raise ValueError("Зарплата должна быть числом.") from e
        if v < 0:
            raise ValueError("Зарплата не может быть отрицательной.")
        self._salary = v

    @property
    def hire_year(self) -> int:
        return self._hire_year

    @hire_year.setter
    def hire_year(self, value: int) -> None:
        try:
            y = int(value)
        except Exception as e:
            raise ValueError("Год поступления должен быть целым числом.") from e

        current_year = date.today().year
        if y < 1900 or y > current_year:
            raise ValueError(
                f"Год поступления должен быть в диапазоне 1900..{current_year}."
            )
        self._hire_year = y

    # -------------------- методы изменения/отображения --------------------
    def update_position(self, new_position: str) -> None:
        self.position = new_position

    def update_salary(self, new_salary: float) -> None:
        self.salary = new_salary

    def update_hire_year(self, new_hire_year: int) -> None:
        self.hire_year = new_hire_year

    def display(self) -> str:
        """Возвращает строку с данными работника (для вывода)."""
        return (
            f"{self.surname_and_initials} | {self.position} | "
            f"{self.salary:,.2f} ₽ | год поступления: {self.hire_year}"
        ).replace(",", " ")

    # -------------------- методы по заданию --------------------
    def experience_years(self, current_year: int | None = None) -> int:
        """Стаж в годах."""
        if current_year is None:
            current_year = date.today().year
        return max(0, int(current_year) - int(self.hire_year))

    def surname_only(self) -> str:
        """Фамилия (первое слово из строки 'Фамилия И.О.')."""
        return self.surname_and_initials.split()[0] if self.surname_and_initials else ""

    def has_experience_more_than(self, years: int) -> bool:
        """Проверка: стаж строго больше, чем years."""
        return self.experience_years() > int(years)
