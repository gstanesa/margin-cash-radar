"""Rebuild Fastenal's Q3 2025 net trade working capital in whole dollars."""
import json
import os
import sys
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK0000815556.json"
DATE = "2025-09-30"
FILING = "0000815556-25-000119"
SNAPSHOT = Path(__file__).resolve().parents[1] / "data" / "fastenal_q3_2025.json"


def fetch_balances():
    # The SEC asks automated visitors to identify themselves.
    request = Request(URL, headers={"User-Agent": os.environ["SEC_USER_AGENT"]})
    with urlopen(request, timeout=30) as response:
        facts = json.load(response)["facts"]["us-gaap"]

    balances = {}
    for tag in ["AccountsReceivableNetCurrent", "InventoryNet", "AccountsPayableCurrent"]:
        rows = facts[tag]["units"]["USD"]
        matches = [row for row in rows if row["end"] == DATE and row["accn"] == FILING]
        if len(matches) != 1:
            raise ValueError(f"Expected one {tag} balance, found {len(matches)}")
        balances[tag] = matches[0]
    return {"source": URL, "unit": "USD", "balances": balances}


if __name__ == "__main__":
    if "--refresh" in sys.argv:
        data = fetch_balances()
    else:
        data = json.loads(SNAPSHOT.read_text())

    balances = data["balances"]
    receivables = balances["AccountsReceivableNetCurrent"]["val"]
    inventory = balances["InventoryNet"]["val"]
    payables = balances["AccountsPayableCurrent"]["val"]
    working_capital = receivables + inventory - payables

    print(f"Fastenal | {DATE} | USD millions")
    print(f"  Receivables     {receivables / 1_000_000:,.1f}")
    print(f"+ Inventory       {inventory / 1_000_000:,.1f}")
    print(f"- Payables        {payables / 1_000_000:,.1f}")
    print(f"= Working capital {working_capital / 1_000_000:,.1f}")

    # Independent check against Gavin's manual reading of the filing.
    if working_capital != 2_725_300_000:
        raise ValueError("Total differs from the filing. Check the three balances.")
    print("PASS — matches the manual total.")
    if "--refresh" in sys.argv:
        SNAPSHOT.write_text(json.dumps(data, indent=2) + "\n")
