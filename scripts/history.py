"""Twenty quarter-end balances, as originally filed. All stored values are USD."""
import csv
from checks import check_dates
import sys
from pathlib import Path
from fastenal import URL
import json
import os
from urllib.request import Request, urlopen

FILE = Path(__file__).resolve().parents[1] / "data" / "quarterly.csv"
TAGS = {"receivables": "AccountsReceivableNetCurrent",
        "inventory": "InventoryNet", "payables": "AccountsPayableCurrent"}


def download():
    request = Request(URL, headers={"User-Agent": os.environ["SEC_USER_AGENT"]})
    with urlopen(request, timeout=30) as response:
        facts = json.load(response)["facts"]["us-gaap"]

    for year in range(2021, 2027):
        for end in ["03-31", "06-30", "09-30", "12-31"]:
            date = f"{year}-{end}"
            if not "2021-12-31" <= date <= "2026-09-30":
                continue
            form = "10-K" if end == "12-31" else "10-Q"
            # Later reports may repeat old balances. Choose the first filing.
            row = {"date": date, "form": form, "unit": "USD"}
            for name, tag in TAGS.items():
                matches = [r for r in facts[tag]["units"]["USD"]
                           if r["end"] == date and r["form"] == form and r["fy"] == year]
                if not matches:
                    raise ValueError(f"Missing {name} for {date}")
                first = min(matches, key=lambda r: r["filed"])
                if sum(r["filed"] == first["filed"] for r in matches) != 1:
                    raise ValueError(f"Ambiguous {name} for {date}")
                for key in ["accn", "filed"]:
                    if row.setdefault(key, first[key]) != first[key]:
                        raise ValueError(f"Mixed filings for {date}")
                row[name] = first["val"]
            yield row


def calculate(row):
    return int(row["receivables"]) + int(row["inventory"]) - int(row["payables"])


if __name__ == "__main__":
    refresh = "--refresh" in sys.argv
    if refresh:
        rows = list(download())
    else:
        with FILE.open() as source:
            rows = list(csv.DictReader(source))

    check_dates(rows)
    if len({r["accn"] for r in rows}) != 20:
        raise ValueError("Expected 20 distinct quarterly filings")
    print("Fastenal (USD millions)\nDate                     AR  Inventory   Payables     Net WC")
    for row in rows:
        total = calculate(row)
        if row["date"] == "2025-09-30" and total != 2_725_300_000:
            raise ValueError("September 2025 differs from the manual check")
        if not refresh and total != int(row["working_capital"]):
            raise ValueError(f"Saved total differs for {row['date']}")
        row["working_capital"] = total
        values = [int(row[key]) for key in [*TAGS, "working_capital"]]
        print(row["date"], "     ", " ".join(f"{v / 1_000_000:10,.1f}" for v in values))

    if refresh:
        with FILE.open("w", newline="") as output:
            writer = csv.DictWriter(output, fieldnames=rows[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
