"""Creates 4 weekly sales CSVs with synthetic data (demo only)."""
import random, csv, datetime as dt
random.seed(11)
products = {"Notebook": 45, "Pen set": 20, "Backpack": 160, "Desk lamp": 120, "Mouse": 90}
regions = ["Cairo", "Giza", "Alexandria"]
start = dt.date(2026, 11, 2)
for w in range(4):
    with open(f"input/sales_week{w+1}.csv", "w", newline="") as fh:
        wr = csv.writer(fh); wr.writerow(["date", "region", "product", "qty", "unit_price"])
        for _ in range(random.randint(60, 90)):
            p = random.choice(list(products))
            wr.writerow([start + dt.timedelta(days=7*w + random.randint(0, 6)), random.choice(regions), p, random.randint(1, 6), products[p]])
print("wrote 4 files in input/")
