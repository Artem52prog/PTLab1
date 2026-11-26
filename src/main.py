# -*- coding: utf-8 -*-
"""Точка входа программы расчёта рейтинга студентов."""

import argparse
import sys

from src.CalcRating import CalcRating
from src.CalcTopStudents import CalcTopStudents
from src.DataReader import DataReader
from src.TextDataReader import TextDataReader
from src.XmlDataReader import XmlDataReader


def get_path_from_arguments(args) -> str:
    """Разобрать аргументы командной строки и вернуть путь к файлу."""
    parser = argparse.ArgumentParser(description="Path to datafile")
    parser.add_argument("-p", dest="path", type=str, required=True,
                        help="Path to datafile")
    parsed = parser.parse_args(args)
    return parsed.path


def get_reader(path: str) -> DataReader:
    """Выбрать читатель данных по расширению файла."""
    lowered = path.lower()
    if lowered.endswith(".txt"):
        return TextDataReader()
    if lowered.endswith(".xml"):
        return XmlDataReader()
    raise ValueError(f"Неподдерживаемый формат файла: {path}")


def main() -> None:
    """Прочитать данные, посчитать рейтинг и вывести результат."""
    path = get_path_from_arguments(sys.argv[1:])
    students = get_reader(path).read(path)
    print("Students: ", students)

    rating = CalcRating(students).calc()
    print("Rating: ", rating)

    top_students = CalcTopStudents(students).calc()
    print("Top students: ", top_students)


if __name__ == "__main__":
    main()
