from __future__ import annotations

from pathlib import Path

from src.cli import main
from .utils import write_csv


def test_cli_outputs_report(tmp_path: Path, capsys):
    data = [
        {
            "name": "Alex",
            "position": "Backend Developer",
            "completed_tasks": 10,
            "performance": 4.8,
            "skills": "Python",
            "team": "API",
            "experience_years": 5,
        }
    ]
    file_path = write_csv(tmp_path / "data.csv", data)

    exit_code = main(["--files", str(file_path), "--report", "performance"])

    assert exit_code == 0
    captured = capsys.readouterr()
    assert "Performance Report" in captured.out
    assert "Backend Developer" in captured.out


def test_cli_reports_unknown_report(tmp_path: Path, capsys):
    data = [
        {
            "name": "Alex",
            "position": "Backend Developer",
            "completed_tasks": 10,
            "performance": 4.8,
            "skills": "Python",
            "team": "API",
            "experience_years": 5,
        }
    ]
    file_path = write_csv(tmp_path / "data.csv", data)

    exit_code = main(["--files", str(file_path), "--report", "unknown"])

    assert exit_code == 1
    captured = capsys.readouterr()
    assert "Unknown report" in captured.err

