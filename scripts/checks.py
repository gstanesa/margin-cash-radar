"""Independent checks for the fixed Fastenal teaching window. Sources in README."""
ENDS = [f"{year}-{suffix}" for year in range(2021, 2027)
        for suffix in ("03-31", "06-30", "09-30", "12-31")][3:-1]

# Standalone sales and gross profit in $100,000 units from earnings releases.
RELEASES = {
    "2021-12-31": (15318, 7129),
    "2022-12-31": (16956, 7684),
    "2023-12-31": (17586, 7994),
    "2024-09-30": (19102, 8586),
    "2024-12-31": (18245, 8182),
    "2025-09-30": (21333, 9658),
    "2025-12-31": (20274, 8987),
}


def check_dates(rows):
    if [r["date"] for r in rows] != ENDS:
        raise ValueError("Expected every quarter from Dec 2021 through Sep 2026 in order")


def check_income(rows, periods):
    check_dates(rows)
    check_dates(periods)
    # September 2021 precedes the balance extract.
    ids = {"2021-09-30": "0000815556-21-000040"}
    ids.update({p["date"]: p["accn"] for p in periods})
    for row, period in zip(rows, periods):
        date = row["date"]
        year = date[:4]
        q4 = date.endswith("12-31")
        start = f"{year}-{int(date[5:7])-2:02d}-01"
        if (row["start"] != start or row["unit"] != "USD"
                or any(row[k] != period[k] for k in ("accn", "filed"))
                or row["is_derived"] != str(q4)
                or row["nine_month_accn"] != (ids[year+"-09-30"] if q4 else "")):
            raise ValueError(f"Invalid period or filing source for {date}")
        if date in RELEASES:
            sales, profit = RELEASES[date]
            delta = int(row["sales"]) - sales * 100_000
            if int(row["gross_profit"]) != profit * 100_000 or delta:
                if (date == "2021-12-31" and delta == 100_000
                        and int(row["gross_profit"]) == profit * 100_000):
                    print("Q4 2021 exception: derived sales exceed the release by $100,000.")
                else:
                    raise ValueError(f"Earnings release mismatch for {date}")
