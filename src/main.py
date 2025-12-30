from __future__ import annotations

import csv
import logging
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXAMPLES_DIR = HERE.parent / "examples"
INPUT_PATH = EXAMPLES_DIR / "sample_input.csv"
OUTPUT_PATH = EXAMPLES_DIR / "sample_output.csv"

logging.basicConfig(
    level=logging.INFO,
    format="[LeadQualificationBot] %(levelname)s - %(message)s",
)


def _ensure_demo_input() -> None:
    if INPUT_PATH.exists():
        return
    EXAMPLES_DIR.mkdir(parents=True, exist_ok=True)
    with INPUT_PATH.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "email",
            "company_size",
            "country",
            "website_visits",
            "email_opens",
            "demo_requested",
        ])
        writer.writerow([
            "alice@example.com",
            "enterprise",
            "USA",
            "15",
            "8",
            "yes",
        ])
        writer.writerow([
            "bob@example.com",
            "smb",
            "Italy",
            "4",
            "1",
            "no",
        ])


def _score(row: dict) -> tuple[int, str]:
    score = 0

    size = (row.get("company_size") or "").lower()
    if size in {"enterprise", "mid-market"}:
        score += 30
    elif size in {"smb", "small"}:
        score += 15

    try:
        visits = int(row.get("website_visits") or 0)
    except ValueError:
        visits = 0
    try:
        opens = int(row.get("email_opens") or 0)
    except ValueError:
        opens = 0

    score += min(visits * 2, 20)
    score += min(opens * 3, 30)

    demo = (row.get("demo_requested") or "").strip().lower()
    if demo in {"yes", "y", "true"}:
        score += 30

    if score >= 70:
        segment = "HOT"
    elif score >= 40:
        segment = "WARM"
    else:
        segment = "COLD"

    return score, segment


def run() -> None:
    _ensure_demo_input()

    with INPUT_PATH.open(newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        rows = list(reader)

    if not rows:
        logging.warning("No leads to score.")
        return

    out_fieldnames = fieldnames + ["score", "segment"]
    with OUTPUT_PATH.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=out_fieldnames)
        writer.writeheader()
        for row in rows:
            score, segment = _score(row)
            row["score"] = score
            row["segment"] = segment
            writer.writerow(row)

    logging.info("Scored %d leads -> %s", len(rows), OUTPUT_PATH)


if __name__ == "__main__":
    run()
