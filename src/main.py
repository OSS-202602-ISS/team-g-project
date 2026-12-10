
"""Student Attendance Checker."""

from __future__ import annotations

import argparse

from rich.console import Console
from rich.table import Table

from src import io_utils, process

console = Console()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Student Attendance Checker"
    )
    parser.add_argument(
        "--input",
        default="data/attendance.csv",
        help="Attendance CSV file"
    )
    parser.add_argument(
        "--excel",
        default="low_attendance.xlsx",
        help="Excel output file"
    )
    args = parser.parse_args()

    records = io_utils.read_records(args.input)

    try:
        attendance = process.calculate_attendance(records)
        low_attendance = process.find_low_attendance(attendance)
    except (ValueError, KeyError, TypeError) as error:
        console.print(f"[red]Invalid attendance data: {error}[/red]")
        return 1

    table = Table(title="Students Below 75% Attendance")
    table.add_column("Name")
    table.add_column("Total Classes", justify="right")
    table.add_column("Attended Classes", justify="right")
    table.add_column("Attendance %", justify="right")

    for student in low_attendance:
        table.add_row(
            str(student["name"]),
            str(student["total_classes"]),
            str(student["attended_classes"]),
            f"{student['attendance_percentage']}%"
        )

    console.print(table)
    console.print(
        f"Found {len(low_attendance)} student(s) below 75% attendance."
    )

    io_utils.save_excel(low_attendance, args.excel)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
