# Лабораторная работа № 1 по дисциплине «Технологии программирования»

Проект рассчитывает средний рейтинг студентов по дисциплинам.
Данные о студентах и их оценках хранятся в текстовом файле `data/data.txt`.

## Структура проекта

```
rating
├── .github/workflows/github-actions-testing.yml
├── data/data.txt
├── src
│   ├── CalcRating.py
│   ├── DataReader.py
│   ├── TextDataReader.py
│   ├── Types.py
│   └── main.py
├── test
│   ├── test_CalcRating.py
│   ├── test_TextDataReader.py
│   └── test_main.py
├── README.md
└── requirements.txt
```

## Запуск

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:PYTHONPATH = "./"
pycodestyle src test
pytest test
python -m src.main -p data/data.txt
```
