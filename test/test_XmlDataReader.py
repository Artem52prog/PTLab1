# -*- coding: utf-8 -*-
"""Модульные тесты класса XmlDataReader (вариант 7)."""

import pytest

from src.Types import DataType
from src.XmlDataReader import XmlDataReader


XML_CONTENT = """<?xml version="1.0" encoding="UTF-8"?>
<root>
    <student name="Иванов Константин Дмитриевич">
        <subject name="математика">91</subject>
        <subject name="химия">100</subject>
    </student>
    <student name="Петров Петр Семенович">
        <subject name="русский язык">87</subject>
        <subject name="литература">78</subject>
    </student>
</root>
"""


def write_xml(tmpdir, content: str) -> str:
    """Записать XML-содержимое во временный файл и вернуть путь."""
    path = tmpdir.join("data.xml")
    path.write_text(content, encoding="utf-8")
    return str(path)


class TestXmlDataReader:
    """Тесты чтения данных из XML-файла."""

    @pytest.fixture()
    def file_and_data_content(self) -> tuple[str, DataType]:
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
        return XML_CONTENT, data

    def test_read(self, tmpdir,
                  file_and_data_content: tuple[str, DataType]) -> None:
        path = write_xml(tmpdir, file_and_data_content[0])
        assert XmlDataReader().read(path) == file_and_data_content[1]

    def test_read_empty_root(self, tmpdir) -> None:
        path = write_xml(tmpdir, '<?xml version="1.0"?><root/>')
        assert XmlDataReader().read(path) == {}

    def test_read_student_without_subjects(self, tmpdir) -> None:
        path = write_xml(tmpdir, '<root><student name="Иванов"/></root>')
        assert XmlDataReader().read(path) == {"Иванов": []}

    def test_read_without_name(self, tmpdir) -> None:
        path = write_xml(tmpdir, "<root><student/></root>")
        with pytest.raises(ValueError):
            XmlDataReader().read(path)

    def test_read_without_subject_name(self, tmpdir) -> None:
        path = write_xml(
            tmpdir,
            '<root><student name="Иванов">'
            "<subject>80</subject></student></root>")
        with pytest.raises(ValueError):
            XmlDataReader().read(path)

    def test_read_without_score(self, tmpdir) -> None:
        path = write_xml(
            tmpdir,
            '<root><student name="Иванов">'
            '<subject name="математика"/></student></root>')
        with pytest.raises(ValueError):
            XmlDataReader().read(path)

    def test_read_with_blank_score(self, tmpdir) -> None:
        path = write_xml(
            tmpdir,
            '<root><student name="Иванов">'
            '<subject name="математика">  </subject></student></root>')
        with pytest.raises(ValueError):
            XmlDataReader().read(path)

    def test_read_not_integer_score(self, tmpdir) -> None:
        path = write_xml(
            tmpdir,
            '<root><student name="Иванов">'
            '<subject name="математика">abc</subject></student></root>')
        with pytest.raises(ValueError):
            XmlDataReader().read(path)

    def test_read_negative_score(self, tmpdir) -> None:
        path = write_xml(
            tmpdir,
            '<root><student name="Иванов">'
            '<subject name="математика">-1</subject></student></root>')
        with pytest.raises(ValueError):
            XmlDataReader().read(path)

    def test_read_score_above_maximum(self, tmpdir) -> None:
        path = write_xml(
            tmpdir,
            '<root><student name="Иванов">'
            '<subject name="математика">101</subject></student></root>')
        with pytest.raises(ValueError):
            XmlDataReader().read(path)

    def test_read_twice_resets_state(self, tmpdir) -> None:
        reader = XmlDataReader()
        first = write_xml(
            tmpdir,
            '<root><student name="Иванов">'
            '<subject name="химия">70</subject></student></root>')
        assert reader.read(first) == {"Иванов": [("химия", 70)]}
        second = tmpdir.join("second.xml")
        second.write_text(
            '<root><student name="Петров">'
            '<subject name="химия">90</subject></student></root>',
            encoding="utf-8")
        assert reader.read(str(second)) == {"Петров": [("химия", 90)]}
