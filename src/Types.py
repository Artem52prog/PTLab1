# -*- coding: utf-8 -*-
"""Общие типы данных проекта.

DataType описывает данные о студентах: имя студента -> список пар
(название дисциплины, балл).

RatingType описывает результат расчёта: имя студента -> средний балл.
"""

DataType = dict[str, list[tuple[str, int]]]
RatingType = dict[str, float]
