"""Base abstractions for reporting."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, Iterable, List, Sequence, Type

from ..models import EmployeeRecord


@dataclass
class ReportTable:
    """Serializable structure returned by each report."""

    title: str
    headers: List[str]
    rows: List[List[object]]


class Report(ABC):
    """Base class for report implementations."""

    name: str
    description: str

    @abstractmethod
    def generate(self, employees: Sequence[EmployeeRecord]) -> ReportTable:
        """Produce the report output."""


class ReportRegistry:
    """Simple registry/factory for report implementations."""

    def __init__(self) -> None:
        self._reports: Dict[str, Type[Report]] = {}

    def register(self, report_cls: Type[Report]) -> Type[Report]:
        name = getattr(report_cls, "name", None)
        if not name:
            raise ValueError("Report classes must define a 'name' attribute.")
        key = name.lower()
        if key in self._reports:
            raise ValueError(f"Report '{name}' already registered.")
        self._reports[key] = report_cls
        return report_cls

    def names(self) -> List[str]:
        return sorted(self._reports.keys())

    def create(self, name: str, **kwargs) -> Report:
        report_cls = self._reports.get(name.lower())
        if report_cls is None:
            available = ", ".join(self.names())
            raise ValueError(f"Unknown report '{name}'. Available: {available or 'none'}.")
        return report_cls(**kwargs)  # type: ignore[arg-type]


registry = ReportRegistry()

__all__ = ["Report", "ReportTable", "ReportRegistry", "registry"]

