# -*- coding: utf-8 -*-
"""Чтение данных о студентах из простых текстовых файлов."""

from src.DataReader import DataReader
from src.Types import DataType


class TextDataReader(DataReader):
    """Читает данные из текстового файла.

    Формат файла: имя студента записывается с начала строки, а каждая
    дисциплина — на отдельной строке с отступом в виде
    "название:балл".
    """

    def __init__(self) -> None:
        self.key: str = ""
        self.students: DataType = {}

    def read(self, path: str) -> DataType:
        """Прочитать данные из текстового файла path."""
        self.students = {}
        with open(path, encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                if not line.startswith(" "):
                    self.key = line.strip()
                    self.students[self.key] = []
                else:
                    subject, score = line.split(":", maxsplit=1)
                    self.students[self.key].append(
                        (subject.strip(), int(score.strip())))
        return self.students
