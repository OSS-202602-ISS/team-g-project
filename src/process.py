
def filter_records(records: list[dict], min_score: int) -> list[dict]:
    """Keep records whose score is greater than or equal to min_score."""
    return [r for r in records if r["score"] >= min_score]


def format_label(record: str) -> str:
    """Format a record as a readable label."""
    return record.strip().title()


def summarize(records: list[dict]) -> dict:
    """Return count, highest-scoring record, and average score."""
    if not records:
        return {
            "count": 0,
            "highest": None,
            "average": 0.0
        }

    return {
        "count": len(records),
        "highest": max(records, key=lambda r: r["score"]),
        "average": round(
            sum(r["score"] for r in records) / len(records), 1
        )
    }


def calculate_attendance(records: list[dict]) -> list[dict]:
    """Calculate attendance percentage for each student."""
    results = []

    for record in records:
        total = record["total_classes"]
        attended = record["attended_classes"]

        if total <= 0 or attended < 0 or attended > total:
            raise ValueError(f"Invalid attendance data for {record['name']}")

        percentage = round((attended / total) * 100, 1)

        results.append({
            "name": record["name"],
            "total_classes": total,
            "attended_classes": attended,
            "attendance_percentage": percentage
        })

    return results


def find_low_attendance(records: list[dict], threshold: float = 75.0) -> list[dict]:
    """Return students whose attendance is below the threshold."""
    return [
        record for record in records
        if record["attendance_percentage"] < threshold
    ]
