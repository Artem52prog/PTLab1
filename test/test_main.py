# -*- coding: utf-8 -*-
"""Модульные тесты вспомогательных функций main.py."""

import pytest

from src.main import get_path_from_arguments


class TestMain:
    """Тесты разбора аргументов командной строки."""

    @pytest.fixture()
    def correct_arguments_string(self) -> tuple[list[str], str]:
        return ["-p", "/home/user/file.txt"], "/home/user/file.txt"

    @pytest.fixture()
    def noncorrect_arguments_string(self) -> list[str]:
        return ["/home/user/file.txt"]

    def test_get_path_from_correct_arguments(
            self, correct_arguments_string: tuple[list[str], str]) -> None:
        path = get_path_from_arguments(correct_arguments_string[0])
        assert path == correct_arguments_string[1]

    def test_get_path_from_noncorrect_arguments(
            self, noncorrect_arguments_string: list[str]) -> None:
        with pytest.raises(SystemExit) as error:
            get_path_from_arguments(noncorrect_arguments_string[0])
        assert error.type == SystemExit
