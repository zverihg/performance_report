"""Command line interface for developer performance reports."""

from __future__ import annotations

import argparse
import sys
from typing import Iterable, Sequence

from tabulate import tabulate

from .reporting import load_employees, registry


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dev-performance-report",
        description="Generate analytics reports based on developer CSV exports.",
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Paths to CSV files containing employee data.",
    )
    available = ", ".join(registry.names()) or "performance"
    parser.add_argument(
        "--report",
        required=True,
        help=f"Report name to generate (available: {available}).",
    )
    return parser


def render_table(headers: Sequence[str], rows: Iterable[Sequence[object]]) -> str:
    return tabulate(rows, headers=headers, tablefmt="github", floatfmt=".2f")


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        employees = load_employees(args.files)
        report = registry.create(args.report)
        table = report.generate(employees)
    except FileNotFoundError as exc:
        print(f"File not found: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print(table.title)
    print(render_table(table.headers, table.rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

