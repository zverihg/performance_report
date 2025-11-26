"""Performance report implementation."""

from __future__ import annotations

from collections import defaultdict
from statistics import mean
from typing import Sequence

from ..models import EmployeeRecord
from .base import Report, ReportTable, registry


@registry.register
class PerformanceReport(Report):
    """Aggregates average performance by position."""

    name = "performance"
    description = "Average performance grouped by position."

    def generate(self, employees: Sequence[EmployeeRecord]) -> ReportTable:
        if not employees:
            return ReportTable(
                title="Performance Report",
                headers=["Position", "Average Performance"],
                rows=[],
            )

        grouped: dict[str, list[float]] = defaultdict(list)
        for record in employees:
            grouped[record.position].append(record.performance)

        rows = [
            [position, round(mean(values), 2)]
            for position, values in grouped.items()
        ]
        rows.sort(key=lambda row: row[1], reverse=True)

        return ReportTable(
            title="Performance Report",
            headers=["Position", "Average Performance"],
            rows=rows,
        )

