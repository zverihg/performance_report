"""Reporting package exposing public helpers."""

from importlib import import_module

from .loader import load_employees
from .reports.base import registry

# Ensure default reports register themselves on import.
import_module(f"{__name__}.reports.performance")

__all__ = ["load_employees", "registry"]

