from __future__ import annotations

from src.reporting.models import EmployeeRecord
from src.reporting.reports.performance import PerformanceReport


def make_employee(name: str, position: str, performance: float) -> EmployeeRecord:
    return EmployeeRecord(
        name=name,
        position=position,
        completed_tasks=10,
        performance=performance,
        skills="Python",
        team="API",
        experience_years=3,
    )


def test_performance_report_groups_and_sorts():
    employees = [
        make_employee("Alex", "Backend", 4.8),
        make_employee("Maria", "Frontend", 4.5),
        make_employee("John", "Backend", 5.0),
    ]

    report = PerformanceReport()
    table = report.generate(employees)

    assert table.headers == ["Position", "Average Performance"]
    assert table.rows[0][0] == "Backend"
    assert table.rows[0][1] == 4.9
    assert table.rows[1][0] == "Frontend"

