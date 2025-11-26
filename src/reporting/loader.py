"""Utilities for loading employee data from CSV files."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable, List, Sequence

from .models import EmployeeRecord


def load_employees(paths: Sequence[str | Path]) -> List[EmployeeRecord]:
    """Load employees from CSV files."""
    if not paths:
        raise ValueError("At least one file must be provided.")

    records: list[EmployeeRecord] = []
    for raw_path in paths:
        path = Path(raw_path)
        if not path.exists():
            raise FileNotFoundError(path)

        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if not row:
                    continue
                records.append(EmployeeRecord.from_row(row))

    return records

