# -*- coding: utf-8 -*-
"""Модульные тесты класса CalcRating."""

import pytest

from src.CalcRating import CalcRating
from src.Types import DataType, RatingType


class TestCalcRating:
    """Тесты расчёта среднего рейтинга."""

    @pytest.fixture()
    def input_data(self) -> tuple[DataType, RatingType]:
        data: DataType = {
            "Абрамов Петр Сергеевич": [
                ("математика", 80),
                ("русский язык", 76),
                ("программирование", 100)
            ],
            "Петров Игорь Владимирович": [
                ("математика", 61),
                ("русский язык", 80),
                ("программирование", 78),
                ("литература", 97)
            ]
        }
        rating_scores: RatingType = {
            "Абрамов Петр Сергеевич": 85.3333,
            "Петров Игорь Владимирович": 79.0000
        }
        return data, rating_scores

    def test_init_calc_rating(self, input_data: tuple[DataType,
                                                      RatingType]) -> None:
        calc_rating = CalcRating(input_data[0])
        assert input_data[0] == calc_rating.data

    def test_calc(self, input_data: tuple[DataType, RatingType]) -> None:
        rating = CalcRating(input_data[0]).calc()
        for student in rating.keys():
            rating_score = rating[student]
            expected = input_data[1][student]
            assert pytest.approx(rating_score, abs=0.001) == expected

    def test_calc_empty_data(self) -> None:
        assert CalcRating({}).calc() == {}

    def test_calc_student_without_subjects(self) -> None:
        with pytest.raises(ValueError):
            CalcRating({"Иванов Иван Иванович": []}).calc()

    def test_calc_returns_single_subject_score(self) -> None:
        rating = CalcRating({"Иванов Иван Иванович": [("химия", 70)]}).calc()
        assert rating == {"Иванов Иван Иванович": 70.0}

    def test_calc_uses_all_subjects(self) -> None:
        rating = CalcRating({
            "Иванов Иван Иванович": [("химия", 60), ("физика", 90)]
        }).calc()
        assert rating["Иванов Иван Иванович"] == pytest.approx(75.0)
