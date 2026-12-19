"""Load the two CSVs into temporary SQLite tables and run ratios.sql."""
import csv
import sqlite3
from pathlib import Path
from checks import check_income

root = Path(__file__).resolve().parents[1]
db = sqlite3.connect(":memory:")


def load(table, filename, columns):
    with (root / "data" / filename).open() as source:
        rows = list(csv.DictReader(source))
    # A primary key prevents a duplicate quarter from multiplying the join.
    db.execute(f"CREATE TABLE {table} (date TEXT PRIMARY KEY, accn TEXT, {columns})")
    names = [field[1] for field in db.execute(f"PRAGMA table_info({table})")]
    marks = ", ".join("?" for _ in names)
    db.executemany(f"INSERT INTO {table} VALUES ({marks})",
                   [[row[name] for name in names] for row in rows])
    return rows


balances = load("balances", "quarterly.csv", "receivables INTEGER, inventory INTEGER, payables INTEGER")
income = load("income", "income.csv", "start TEXT, sales INTEGER, cost_of_sales INTEGER, gross_profit INTEGER")
check_income(income, balances)
results = db.execute((root / "sql" / "ratios.sql").read_text()).fetchall()
if len(results) != len(balances) or sum(row[-1] is not None for row in results) != 19:
    raise ValueError("Expected 20 matched quarters and 19 complete cash cycles")
print("Quarter      Margin %      DSO      DIO      DPO      CCC")
for date, *values in results:
    print(date, "  ", " ".join(f"{v:8.2f}" if v is not None else "       —" for v in values))
