from __future__ import annotations

from pathlib import Path

import pytest

from src.reporting.loader import load_employees
from .utils import write_csv


def make_rows(*values: tuple[str, str, int, float, str, str, int]):
    rows = []
    for value in values:
        rows.append(
            {
                "name": value[0],
                "position": value[1],
                "completed_tasks": value[2],
                "performance": value[3],
                "skills": value[4],
                "team": value[5],
                "experience_years": value[6],
            }
        )
    return rows


def test_loads_multiple_files(tmp_path: Path):
    file_a = write_csv(
        tmp_path / "a.csv",
        make_rows(
            ("Alex", "Backend", 10, 4.8, "Python", "API", 5),
        ),
    )
    file_b = write_csv(
        tmp_path / "b.csv",
        make_rows(
            ("Maria", "Frontend", 12, 4.6, "React", "Web", 4),
        ),
    )

    records = load_employees([file_a, file_b])

    assert len(records) == 2
    assert records[0].name == "Alex"
    assert records[1].performance == 4.6


def test_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        load_employees(["missing.csv"])


def test_no_files_error():
    with pytest.raises(ValueError):
        load_employees([])

