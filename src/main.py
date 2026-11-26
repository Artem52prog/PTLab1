# -*- coding: utf-8 -*-
"""Точка входа программы расчёта рейтинга студентов."""

import argparse
import sys

from src.CalcRating import CalcRating
from src.TextDataReader import TextDataReader


def get_path_from_arguments(args) -> str:
    """Разобрать аргументы командной строки и вернуть путь к файлу."""
    parser = argparse.ArgumentParser(description="Path to datafile")
    parser.add_argument("-p", dest="path", type=str, required=True,
                        help="Path to datafile")
    parsed = parser.parse_args(args)
    return parsed.path


def main() -> None:
    """Прочитать данные, посчитать рейтинг и вывести результат."""
    path = get_path_from_arguments(sys.argv[1:])
    students = TextDataReader().read(path)
    print("Students: ", students)

    rating = CalcRating(students).calc()
    print("Rating: ", rating)


if __name__ == "__main__":
    main()
