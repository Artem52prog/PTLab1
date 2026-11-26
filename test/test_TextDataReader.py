# -*- coding: utf-8 -*-
"""Модульные тесты класса TextDataReader."""

import pytest

from src.TextDataReader import TextDataReader
from src.Types import DataType


class TestTextDataReader:
    """Тесты чтения данных из текстового файла."""

    @pytest.fixture()
    def file_and_data_content(self) -> tuple[str, DataType]:
        text = ("Иванов Константин Дмитриевич\n"
                "    математика:91\n"
                "    химия:100\n"
                "Петров Петр Семенович\n"
                "    русский язык:87\n"
                "    литература:78\n")
        data: DataType = {
            "Иванов Константин Дмитриевич": [
                ("математика", 91),
                ("химия", 100)
            ],
            "Петров Петр Семенович": [
                ("русский язык", 87),
                ("литература", 78)
            ]
        }
        return text, data

    @pytest.fixture()
    def filepath_and_data(self, file_and_data_content: tuple[str, DataType],
                          tmpdir) -> tuple[str, DataType]:
        path = tmpdir.mkdir("datadir").join("my_data.txt")
        path.write_text(file_and_data_content[0], encoding="utf-8")
        return str(path), file_and_data_content[1]

    def test_read(self, filepath_and_data: tuple[str, DataType]) -> None:
        file_content = TextDataReader().read(filepath_and_data[0])
        assert file_content == filepath_and_data[1]

    def test_read_skips_blank_lines(self, tmpdir) -> None:
        path = tmpdir.mkdir("blankdir").join("data.txt")
        path.write_text("Иванов Иван Иванович\n"
                        "\n"
                        "    математика:80\n"
                        "\n",
                        encoding="utf-8")
        assert TextDataReader().read(str(path)) == {
            "Иванов Иван Иванович": [("математика", 80)]
        }

    def test_read_twice_resets_state(self, tmpdir) -> None:
        first = tmpdir.mkdir("first").join("a.txt")
        first.write_text("Иванов Иван Иванович\n    химия:70\n",
                         encoding="utf-8")
        second = tmpdir.mkdir("second").join("b.txt")
        second.write_text("Петров Петр Петрович\n    химия:90\n",
                          encoding="utf-8")
        reader = TextDataReader()
        assert reader.read(str(first)) == {
            "Иванов Иван Иванович": [("химия", 70)]
        }
        assert reader.read(str(second)) == {
            "Петров Петр Петрович": [("химия", 90)]
        }
