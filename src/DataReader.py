# -*- coding: utf-8 -*-
"""Абстрактный класс для чтения данных о студентах."""

from abc import ABC, abstractmethod

from src.Types import DataType


class DataReader(ABC):
    """Базовый класс всех читателей файлов с данными.

    Наследники реализуют чтение конкретного формата файла и возвращают
    данные в едином формате DataType.
    """

    @abstractmethod
    def read(self, path: str) -> DataType:
        """Прочитать данные из файла path и вернуть их в формате DataType."""
