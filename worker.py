"""
Модуль worker.py
================
Описание класса WORKER и всех его методов.

Класс описывает работника организации (например, работника отдела,
на базе которого проходится практика — при необходимости достаточно
поменять список должностей и пример данных в main.py).

Поля класса:
    fio        — фамилия и инициалы работника (str)
    position   — название занимаемой должности (str)
    salary     — зарплата (float)
    year_hired — год поступления на работу (int)
"""

from datetime import date


class Worker:
    """Класс, описывающий работника организации."""

    # ------------------------------------------------------------------ #
    #  Конструкторы
    # ------------------------------------------------------------------ #
    def __init__(self, fio="Не указано", position="Не указана",
                 salary=0.0, year_hired=None):
        """
        Конструктор по умолчанию.

        Все параметры имеют значения по умолчанию, поэтому объект можно
        создать как без аргументов — Worker(), так и с любым их набором.
        Если год поступления не задан, берётся текущий год.
        """
        self.fio = fio
        self.position = position
        self.salary = float(salary)
        self.year_hired = year_hired if year_hired is not None else date.today().year

    @classmethod
    def from_string(cls, line, sep=";"):
        """
        Дополнительный конструктор из строки.

        Формат строки: 'Иванов И.И.;Инженер;50000;2015'
        """
        parts = [p.strip() for p in line.split(sep)]
        return cls(parts[0], parts[1], float(parts[2]), int(parts[3]))

    @classmethod
    def from_input(cls):
        """
        Дополнительный конструктор: создаёт объект из данных,
        введённых с клавиатуры.
        """
        fio = input("  Фамилия и инициалы: ").strip()
        position = input("  Должность: ").strip()
        salary = float(input("  Зарплата: "))
        year_hired = int(input("  Год поступления на работу: "))
        return cls(fio, position, salary, year_hired)

    # ------------------------------------------------------------------ #
    #  Деструктор
    # ------------------------------------------------------------------ #
    def __del__(self):
        """Деструктор. Вызывается при удалении объекта сборщиком мусора."""
        # Раскомментируйте строку ниже, чтобы наблюдать удаление объектов:
        # print(f"Объект работника «{self.fio}» удалён.")
        pass

    # ------------------------------------------------------------------ #
    #  Методы задания
    # ------------------------------------------------------------------ #
    def experience(self, current_year=None):
        """Возвращает стаж работы в организации (в годах)."""
        if current_year is None:
            current_year = date.today().year
        return current_year - self.year_hired

    # ------------------------------------------------------------------ #
    #  Служебные методы
    # ------------------------------------------------------------------ #
    def edit(self, fio=None, position=None, salary=None, year_hired=None):
        """
        Изменение полей класса.

        Передаются только те поля, которые нужно изменить;
        остальные остаются без изменений.
        """
        if fio is not None:
            self.fio = fio
        if position is not None:
            self.position = position
        if salary is not None:
            self.salary = float(salary)
        if year_hired is not None:
            self.year_hired = int(year_hired)

    def display(self):
        """Отображение полей класса на экране."""
        print(f"  {self.fio:<20} | {self.position:<18} | "
              f"{self.salary:>10.2f} руб. | принят в {self.year_hired} г. | "
              f"стаж {self.experience()} г.")

    def __str__(self):
        """Строковое представление объекта."""
        return (f"Worker(fio='{self.fio}', position='{self.position}', "
                f"salary={self.salary}, year_hired={self.year_hired})")
