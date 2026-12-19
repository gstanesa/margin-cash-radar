"""Read cached Excel results without launching Excel. All amounts in USD millions."""
from decimal import Decimal as D
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

book = Path(__file__).resolve().parents[1] / "outputs/lesson-05/Fastenal-Completed.xlsx"
with ZipFile(book) as workbook:
    sheet = ElementTree.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
cells = {c.get("r"): c for c in sheet.findall(".//{*}c")}


def value(address):
    return D(cells[address].findtext("{*}v"))


def check(address, expected):
    if cells[address].find("{*}f") is None or round(value(address), 2) != D(expected):
        raise ValueError(f"Recheck {address} against Snowflake: expected {expected}")


for column, expected in [("C", ["57.61", "135.90", "26.17", "167.34"]),
                         ("D", ["59.25", "118.90", "28.63", "149.52"])]:
    for row, target in enumerate(expected, 19):
        check(f"{column}{row}", target)
check("D29", "250.93")

# Independently scale last year's average balances by actual sales and cost growth.
sales_factor = value("D6") / value("C6")
cost_factor = value("D7") / value("C7")
ar = value("C15") * sales_factor - value("D15")
inventory = value("C16") * cost_factor - value("D16")
ap = value("D17") - value("C17") * cost_factor
for label, amount, expected in [
    ("AR", ar, "-43.92"), ("Inventory", inventory, "250.93"),
    ("AP", ap, "36.40"), ("Net", ar + inventory + ap, "243.41")
]:
    if round(amount, 2) != D(expected):
        raise ValueError(f"{label} mismatch: {amount}")
    print(f"{label}: {amount:.2f}M")
