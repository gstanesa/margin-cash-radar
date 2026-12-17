"""Fastenal income statement, one calendar quarter per row, whole USD."""
import csv
import json
import os
import sys
from pathlib import Path
from urllib.request import Request, urlopen

from fastenal import URL

HERE = Path(__file__).parent
OUTPUT = HERE / "income.csv"
TAGS = {
    "sales": "RevenueFromContractWithCustomerExcludingAssessedTax",
    "cost_of_sales": "CostOfGoodsAndServicesSold",
    "gross_profit": "GrossProfit",
}


def amount(facts, tag, start, end, accession=None):
    # One report may contain both the quarter and the year so far.
    rows = [r for r in facts[tag]["units"]["USD"]
            if r["start"] == start and r["end"] == end
            and r["form"] in ("10-Q", "10-K")
            and (r["accn"] == accession if accession else r["fy"] == int(end[:4]))]
    if len(rows) != 1:
        raise ValueError(f"{tag} {start} to {end}: found {len(rows)} records")
    return rows[0]


def quarter(facts, period):
    end = period["date"]
    year = end[:4]
    month = int(end[5:7])
    start = f"{year}-{month - 2:02d}-01"
    result = dict(start=start, date=end, accn=period["accn"], filed=period["filed"],
                  unit="USD", nine_month_accn="")
    for name, tag in TAGS.items():
        if month == 12:
            # A 10-K reports the whole year. Remove January through September.
            annual = amount(facts, tag, year + "-01-01", end, period["accn"])
            nine = amount(facts, tag, year + "-01-01", year + "-09-30")
            if nine["filed"] >= period["filed"] or result["nine_month_accn"] not in ("", nine["accn"]):
                raise ValueError(f"Inconsistent nine-month filing for {year}")
            result["nine_month_accn"] = nine["accn"]
            result[name] = annual["val"] - nine["val"]
        else:
            result[name] = amount(facts, tag, start, end, period["accn"])["val"]
    return result


def main():
    with (HERE / "quarterly.csv").open() as source:
        periods = list(csv.DictReader(source))
    refresh = "--refresh" in sys.argv
    if refresh:
        request = Request(URL, headers={"User-Agent": os.environ["SEC_USER_AGENT"]})
        with urlopen(request, timeout=30) as response:
            facts = json.load(response)["facts"]["us-gaap"]
        rows = [quarter(facts, period) for period in periods]
    else:
        with OUTPUT.open() as source:
            rows = list(csv.DictReader(source))

    if len(rows) != 20 or [(r["date"], r["accn"]) for r in rows] != [
            (p["date"], p["accn"]) for p in periods]:
        raise ValueError("Income and balance periods do not match")
    print("Fastenal | USD millions")
    print("Quarter end      Sales      Cost   Gross profit    Margin")
    for row in rows:
        sales = int(row["sales"])
        cost = int(row["cost_of_sales"])
        profit = sales - cost
        if profit != int(row["gross_profit"]):
            raise ValueError(f"Gross profit mismatch for {row['date']}")
        margin = profit / sales
        print(f"{row['date']}  {sales/1e6:9,.1f} {cost/1e6:9,.1f} {profit/1e6:14,.1f} {margin:9.2%}")
    if refresh:
        with OUTPUT.open("w", newline="") as out:
            writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
