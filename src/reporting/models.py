"""Domain models for reporting."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class EmployeeRecord:
    """Represents a single row from the CSV source."""

    name: str
    position: str
    completed_tasks: int
    performance: float
    skills: str
    team: str
    experience_years: int

    @classmethod
    def from_row(cls, row: Mapping[str, str]) -> "EmployeeRecord":
        """Create a record from a CSV row."""
        try:
            return cls(
                name=row["name"].strip(),
                position=row["position"].strip(),
                completed_tasks=int(row["completed_tasks"]),
                performance=float(row["performance"]),
                skills=row["skills"].strip(),
                team=row["team"].strip(),
                experience_years=int(row["experience_years"]),
            )
        except KeyError as exc:
            raise ValueError(f"Missing column: {exc}") from exc
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Failed to parse row: {row}") from exc

