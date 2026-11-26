# -*- coding: utf-8 -*-
"""Модульные тесты вспомогательных функций main.py."""

import sys

import pytest

from src.main import get_path_from_arguments, get_reader, main
from src.TextDataReader import TextDataReader
from src.XmlDataReader import XmlDataReader


class TestMain:
    """Тесты разбора аргументов и выбора читателя."""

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

    def test_get_reader_text(self) -> None:
        assert isinstance(get_reader("data/data.txt"), TextDataReader)

    def test_get_reader_xml(self) -> None:
        assert isinstance(get_reader("DATA/DATA.XML"), XmlDataReader)

    def test_get_reader_unsupported_format(self) -> None:
        with pytest.raises(ValueError):
            get_reader("data/data.json")

    def test_main_prints_rating(self, monkeypatch, capsys, tmpdir) -> None:
        path = tmpdir.join("data.txt")
        path.write_text("Иванов Иван Иванович\n    химия:90\n",
                        encoding="utf-8")
        monkeypatch.setattr(
            sys, "argv", ["main.py", "-p", str(path)])
        main()
        captured = capsys.readouterr()
        assert "Students:" in captured.out
        assert "Rating:" in captured.out
        assert "Top students:" in captured.out
