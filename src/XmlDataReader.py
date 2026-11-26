# -*- coding: utf-8 -*-
"""Чтение данных о студентах из файлов формата XML (вариант 7).

Ожидаемая структура файла::

    <?xml version="1.0" encoding="UTF-8"?>
    <root>
        <student name="Иванов Иван Иванович">
            <subject name="математика">67</subject>
            <subject name="литература">100</subject>
        </student>
    </root>

Имя студента и название дисциплины хранятся в атрибуте name, а балл —
в тексте элемента subject. Такой формат является корректным XML:
в отличие от примера из методических указаний, имена элементов не
содержат пробелов, поэтому файл успешно разбирается любой
XML-библиотекой.
"""

import xml.etree.ElementTree as ET

from src.DataReader import DataReader
from src.Types import DataType


class XmlDataReader(DataReader):
    """Читает данные о студентах и их оценках из XML-файла."""

    MIN_SCORE = 0
    MAX_SCORE = 100

    def __init__(self) -> None:
        self.students: DataType = {}

    def read(self, path: str) -> DataType:
        """Прочитать данные из XML-файла path.

        :raises ValueError: если структура файла или значения неверны.
        :raises xml.etree.ElementTree.ParseError: если файл не является
            корректным XML.
        """
        self.students = {}
        root = ET.parse(path).getroot()
        for student in root.findall("student"):
            name = (student.get("name") or "").strip()
            if not name:
                raise ValueError("У студента не указано имя (атрибут name)")
            self.students[name] = []
            for subject in student.findall("subject"):
                subject_name = (subject.get("name") or "").strip()
                if not subject_name:
                    raise ValueError(
                        f"У студента {name!r} не указан предмет "
                        "(атрибут name)")
                self.students[name].append(
                    (subject_name, self._parse_score(subject.text, name)))
        return self.students

    @classmethod
    def _parse_score(cls, text: str | None, student: str) -> int:
        """Преобразовать текст элемента subject в целый балл."""
        if text is None or not text.strip():
            raise ValueError(f"У студента {student!r} не указан балл")
        try:
            score = int(text.strip())
        except ValueError as error:
            raise ValueError(
                f"Балл {text!r} студента {student!r} не является целым "
                "числом") from error
        if not cls.MIN_SCORE <= score <= cls.MAX_SCORE:
            raise ValueError(
                f"Балл {score} студента {student!r} вне диапазона "
                f"{cls.MIN_SCORE}..{cls.MAX_SCORE}")
        return score
