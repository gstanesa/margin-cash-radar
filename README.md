# Margin and Cash Radar

How much additional cash would Fastenal need to support sales growth through inventory and customer credit? The first step is checking one historical quarter by hand before automating the calculation.

## Exercise 1 · September 30, 2025

Open [Fastenal’s quarterly filing](https://www.sec.gov/Archives/edgar/data/815556/000081555625000119/fast-20250930.htm). Find the consolidated balance sheets and use the September 30, 2025 column. Write the amounts in millions of dollars.

| Balance | What it means | Your value |
|---|---|---|
| Trade accounts receivable, net | Money customers still owe Fastenal | ___ |
| Inventories | Goods Fastenal holds for sale | ___ |
| Accounts payable | Money Fastenal still owes suppliers | ___ |

Add receivables and inventory, then subtract payables. Why subtract supplier bills? Suppliers have effectively financed that part of the inventory until payment comes due.

Check your total against “Trade working capital, net” in the filing. This is the amount tied up on one date. To measure the change, repeat the calculation for September 30, 2024 using the working capital comparison table and subtract the earlier total.

## Exercise 2 · Check your answer with Python

Run `python3 fastenal.py` from this folder. It reads [three saved SEC records](fastenal_q3_2025.json). Find each `val` (whole dollars) and divide by one million to compare with the filing. The expected total is used only after the calculation.

To download the records again, replace the example contact with your own in Terminal. No extra packages are needed.

```sh
SEC_USER_AGENT='Your Name you@example.com' python3 fastenal.py --refresh
```

The [script](fastenal.py) checks both the balance date and the filing ID because later reports can repeat the same balance. It saves the three rows only after the total matches. See [the handoff](HANDOFF.md) for the next exercise.
