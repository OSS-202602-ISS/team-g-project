
"""Input and output helpers for the Student Attendance Checker."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from pandas.errors import EmptyDataError
import yaml
from loguru import logger
from rich.console import Console
from rich.table import Table

console = Console()


def load_config(path: str | Path) -> dict:
    """Read config.yaml into a plain dictionary."""
    with open(path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    logger.info("Loaded config from {}", path)
    return config or {}


def read_records(path: str | Path) -> list[dict]:
    """Read attendance records from a CSV file."""
    try:
        frame = pd.read_csv(path)
    except EmptyDataError:
        logger.warning("Input CSV {} is empty", path)
        return []
    except FileNotFoundError:
        logger.error("Input CSV file not found: {}", path)
        raise SystemExit(1)

    required_columns = {
        "name",
        "total_classes",
        "attended_classes",
    }

    missing_columns = required_columns - set(frame.columns)

    if missing_columns:
        raise ValueError(
            f"CSV is missing required columns: {', '.join(sorted(missing_columns))}"
        )

    records = frame.to_dict(orient="records")
    logger.info("Read {} attendance records from {}", len(records), path)
    return records


def render_table(
    records: list[dict],
    title: str = "Student Attendance Results",
) -> None:
    """Display attendance records in a formatted terminal table."""
    table = Table(title=title)

    table.add_column("Name")
    table.add_column("Total Classes", justify="right")
    table.add_column("Attended Classes", justify="right")
    table.add_column("Attendance (%)", justify="right")
    table.add_column("Status")

    for record in records:
        percentage = record.get("attendance_percentage", 0.0)
        status = "LOW" if percentage < 75 else "OK"

        table.add_row(
            str(record["name"]),
            str(record["total_classes"]),
            str(record["attended_classes"]),
            f"{percentage:.1f}%",
            status,
        )

    console.print(table)


def save_excel(records: list[dict], path: str | Path) -> None:
    """Save attendance records to an Excel file."""
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    pd.DataFrame(records).to_excel(output_path, index=False)

    logger.info("Saved {} records to {}", len(records), output_path)
    console.print(f"Saved [bold]{output_path}[/bold]")
