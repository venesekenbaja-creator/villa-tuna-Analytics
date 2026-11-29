import csv, os
from datetime import date
FILE = "sales_log.csv"
print("\n=== VILLA TUNA - DAILY SALES + WASTE LOG ===")
print("Type numbers only, press Enter. Type 0 if none.")
today = str(date.today())
revenue = input("Total Revenue today (P): ")
waste_kg = input("Total Waste today (kg, e.g. 2.5): ")
waste_item = input("Most wasted item (e.g. Kinilaw): ")
waste_reason = input("Why wasted? (over-prep / spoiled / leftover): ")
sold = input("Total servings sold: ")
if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date","revenue","waste_kg","waste_item","waste_reason","servings"])
with open(FILE, "a", newline="") as f:
    w = csv.writer(f)
    w.writerow([today, revenue, waste_kg, waste_item, waste_reason, sold])
print(f"\nSaved! {today} - P{revenue} revenue, {waste_kg}kg waste ({waste_item})")
print("Run: python report.py to see totals\n")
