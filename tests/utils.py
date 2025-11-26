"""Test helpers."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable, Mapping


FIELDNAMES = [
    "name",
    "position",
    "completed_tasks",
    "performance",
    "skills",
    "team",
    "experience_years",
]


def write_csv(path: Path, rows: Iterable[Mapping[str, object]]) -> Path:
    """Write rows to CSV for tests."""
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)
    return path

