# Developer Performance Report

CLI утилита, которая объединяет CSV файлы с данными о сотрудниках и строит таблицу **performance** (средняя эффективность по позициям).

## Установка

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -e .[test]
```

## Запуск

```bash
python -m src.cli --files employees1.csv employees2.csv --report performance
```

На экран будет выведена таблица с колонками `Position` и `Average Performance`, отсортированная по эффективности по убыванию.

## Тесты

```bash
pytest --cov=src
```

## Добавление нового отчёта

1. Создайте класс, наследующийся от `Report` в каталоге `src/reporting/reports`.
2. Реализуйте метод `generate`, возвращающий `ReportTable`.
3. Зарегистрируйте отчёт декоратором `@registry.register`.

После этого отчёт будет доступен через параметр `--report`.

