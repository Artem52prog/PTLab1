# -*- coding: utf-8 -*-
"""Модульные тесты класса CalcTopStudents."""

import pytest

from src.CalcTopStudents import CalcTopStudents
from src.Types import DataType


class TestCalcTopStudents:
    """Тесты определения студентов с максимальным средним баллом."""

    def test_single_best_student(self) -> None:
        data: DataType = {
            "Иванов Иван Иванович": [("математика", 90), ("химия", 80)],
            "Петров Петр Петрович": [("математика", 70), ("химия", 60)]
        }
        assert CalcTopStudents(data).calc() == ["Иванов Иван Иванович"]

    def test_several_best_students(self) -> None:
        data: DataType = {
            "Иванов Иван Иванович": [("математика", 90)],
            "Петров Петр Петрович": [("математика", 90)],
            "Сидоров Сидор Сидорович": [("математика", 10)]
        }
        assert CalcTopStudents(data).calc() == [
            "Иванов Иван Иванович",
            "Петров Петр Петрович"
        ]

    def test_empty_data(self) -> None:
        assert CalcTopStudents({}).calc() == []

    def test_rating_is_filled_after_calc(self) -> None:
        calculator = CalcTopStudents({"Иванов Иван Иванович": [("химия", 90)]})
        calculator.calc()
        assert calculator.rating == {"Иванов Иван Иванович": 90.0}

    def test_student_without_subjects_raises(self) -> None:
        with pytest.raises(ValueError):
            CalcTopStudents({"Иванов Иван Иванович": []}).calc()
