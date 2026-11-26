# -*- coding: utf-8 -*-
"""Определение студентов с максимальным средним баллом.

Дополнительная характеристика студентов для варианта 7: в таблице
индивидуальных заданий расчётная процедура для этого варианта не
задана, поэтому реализован осмысленный расчёт на основе уже
существующего среднего рейтинга.
"""

from math import isclose

from src.CalcRating import CalcRating
from src.Types import DataType, RatingType


class CalcTopStudents:
    """Находит студентов с наибольшим средним рейтингом.

    Если максимальный рейтинг делят несколько студентов, возвращаются
    все они в порядке появления в исходных данных.
    """

    def __init__(self, data: DataType) -> None:
        self.data: DataType = data
        self.rating: RatingType = {}

    def calc(self) -> list[str]:
        """Вернуть список студентов с максимальным средним баллом."""
        self.rating = CalcRating(self.data).calc()
        if not self.rating:
            return []
        best = max(self.rating.values())
        return [name for name, score in self.rating.items()
                if isclose(score, best, abs_tol=1e-9)]
