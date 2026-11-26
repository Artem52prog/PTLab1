# -*- coding: utf-8 -*-
"""Расчёт среднего рейтинга студентов по дисциплинам."""

from src.Types import DataType, RatingType


class CalcRating:
    """Считает средний балл каждого студента."""

    def __init__(self, data: DataType) -> None:
        self.data: DataType = data
        self.rating: RatingType = {}

    def calc(self) -> RatingType:
        """Вернуть словарь "имя студента" -> "средний балл"."""
        self.rating = {}
        for key in self.data:
            subjects = self.data[key]
            if not subjects:
                raise ValueError(
                    f"У студента {key!r} нет ни одной оценки")
            self.rating[key] = 0.0
            for subject in subjects:
                self.rating[key] += subject[1]
            self.rating[key] /= len(subjects)
        return self.rating
