import csv
import sqlite3
from pathlib import Path

DB_PATH = Path("data/applications.db")


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                status TEXT NOT NULL,
                applied_date TEXT NOT NULL,
                notes TEXT DEFAULT ''
            )
            """
        )


def add_application(company: str, role: str, status: str, applied_date: str, notes: str = "") -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO applications (company, role, status, applied_date, notes) VALUES (?, ?, ?, ?, ?)",
            (company, role, status, applied_date, notes),
        )


def list_applications() -> list[tuple]:
    with sqlite3.connect(DB_PATH) as conn:
        return conn.execute(
            "SELECT id, company, role, status, applied_date, notes FROM applications ORDER BY id DESC"
        ).fetchall()


def export_csv(output_path: str = "data/applications_export.csv") -> None:
    rows = list_applications()
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "company", "role", "status", "applied_date", "notes"])
        writer.writerows(rows)


def main() -> None:
    init_db()
    if not list_applications():
        add_application("Example Corp", "Operations Analyst", "Applied", "2026-12-30", "Follow up in 7 days")
    export_csv()
    for row in list_applications():
        print(row)


if __name__ == "__main__":
    main()
