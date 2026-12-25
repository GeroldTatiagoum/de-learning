"""Genera i dati dell'assessment 00. Solo libreria standard, output deterministico.

Uso:  uv run python setup_assessment.py
Crea: data/orders_export.csv, data/events.jsonl, data/assessment.db
"""

import json
import random
import sqlite3
from pathlib import Path

DATA = Path("data")

ORDERS_CSV = """\
order_id;customer_id;order_date;amount;status;updated_at
1001;C01;2026-03-01;120,50;COMPLETED;2026-03-01T10:00:00
1002;C02;01/03/2026;1.234,50;COMPLETED;2026-03-01T11:30:00
1003;C03;2026-03-02;99.90;PENDING;2026-03-02T09:00:00
1003;C03;2026-03-02;99.90;COMPLETED;2026-03-03T08:15:00
1004;;2026-03-02;45,00;COMPLETED;2026-03-02T12:00:00
1005;C04;2026-02-30;60,00;COMPLETED;2026-03-02T12:10:00
1006;C05;03/03/2026;N/A;COMPLETED;2026-03-03T14:00:00
1007;C01;2026-03-03;-15,00;COMPLETED;2026-03-03T15:00:00
1008; C02 ;2026-03-04; 75.00 ;completed;2026-03-04T09:45:00
1009;C06;04/03/2026;310,00;CANCELLED;2026-03-05T10:00:00
1009;C06;04/03/2026;310,00;COMPLETED;2026-03-04T10:00:00
1010;C03;2026-03-05;0;COMPLETED;2026-03-05T16:20:00
1002;C02;01/03/2026;abc;COMPLETED;2026-03-06T08:00:00
;C07;2026-03-06;20,00;COMPLETED;2026-03-06T09:00:00
"""

SCHEMA = """
CREATE TABLE customers (customer_id TEXT PRIMARY KEY, name TEXT, region TEXT);
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY, customer_id TEXT, order_date TEXT, status TEXT);
CREATE TABLE order_items (
    order_id INTEGER, product TEXT, quantity INTEGER, unit_price INTEGER);
CREATE TABLE payments (payment_id INTEGER PRIMARY KEY, order_id INTEGER, amount INTEGER);
CREATE TABLE customer_changes (
    change_id INTEGER PRIMARY KEY, customer_id TEXT, email TEXT, city TEXT,
    op TEXT, changed_at TEXT);
"""

CUSTOMERS = [
    ("C01", "Alfa Srl", "Nord"),
    ("C02", "Beta Spa", "Nord"),
    ("C03", "Gamma Srl", "Nord"),
    ("C04", "Delta Snc", "Nord"),
    ("C05", "Epsilon Srl", "Centro"),
    ("C06", "Zeta Spa", "Centro"),
    ("C07", "Eta Srl", "Centro"),
]
ORDERS = [
    (1, "C01", "2026-01-10", "COMPLETED"),
    (2, "C01", "2026-02-11", "COMPLETED"),
    (3, "C02", "2026-01-15", "COMPLETED"),
    (4, "C03", "2026-01-20", "COMPLETED"),
    (5, "C04", "2026-02-02", "COMPLETED"),
    (6, "C04", "2026-02-20", "CANCELLED"),
    (7, "C05", "2026-01-05", "COMPLETED"),
    (8, "C06", "2026-02-07", "COMPLETED"),
    (9, "C05", "2026-03-01", "PENDING"),
]
ITEMS = [
    (1, "sensor", 2, 100),
    (1, "cable", 5, 10),
    (2, "gateway", 1, 400),
    (3, "sensor", 3, 100),
    (4, "gateway", 1, 300),
    (5, "cable", 10, 10),
    (6, "gateway", 5, 400),
    (7, "sensor", 1, 100),
    (7, "cable", 2, 10),
    (8, "gateway", 2, 400),
    (9, "sensor", 9, 100),
]
PAYMENTS = [
    (1, 1, 150),
    (2, 1, 100),
    (3, 2, 400),
    (4, 3, 300),
    (5, 4, 300),
    (6, 5, 100),
    (7, 7, 60),
    (8, 7, 60),
    (9, 8, 500),
]
CHANGES = [
    (1, "C01", "info@alfa.example", "Torino", "I", "2026-01-01T09:00:00"),
    (2, "C02", "info@beta.example", "Milano", "I", "2026-01-01T09:05:00"),
    (3, "C01", "info@alfa.example", "Milano", "U", "2026-02-01T10:00:00"),
    (4, "C03", "info@gamma.example", "Genova", "I", "2026-02-03T08:00:00"),
    (5, "C02", None, None, "D", "2026-02-10T12:00:00"),
    (6, "C03", "ops@gamma.example", "Genova", "U", "2026-02-15T08:00:00"),
    (7, "C03", "admin@gamma.example", "Genova", "U", "2026-02-15T08:00:00"),
]


def write_events(path: Path, rows: int = 200_000) -> None:
    rng = random.Random(42)
    countries = ["IT", "DE", "FR", "ES"]
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for i in range(rows):
            event = {
                "event_id": i,
                "type": rng.choice(["view", "view", "view", "cart", "purchase"]),
                "country": rng.choice(countries),
            }
            if event["type"] == "purchase":
                event["amount_cents"] = rng.randint(500, 50_000)
            line = json.dumps(event)
            if i % 20_011 == 0:
                line = line[: len(line) // 2]  # riga troncata
            f.write(line + "\n")


def write_db(path: Path) -> None:
    path.unlink(missing_ok=True)
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA)
    for table, rows in [
        ("customers", CUSTOMERS),
        ("orders", ORDERS),
        ("order_items", ITEMS),
        ("payments", PAYMENTS),
        ("customer_changes", CHANGES),
    ]:
        marks = ",".join("?" * len(rows[0]))
        conn.executemany(f"INSERT INTO {table} VALUES ({marks})", rows)
    conn.commit()
    conn.close()


def main() -> None:
    DATA.mkdir(exist_ok=True)
    with (DATA / "orders_export.csv").open("w", encoding="utf-8", newline="\n") as f:
        f.write(ORDERS_CSV)
    write_events(DATA / "events.jsonl")
    write_db(DATA / "assessment.db")
    print(f"Dati creati in {DATA.resolve()}")


if __name__ == "__main__":
    main()
