import csv, os
FILE = "sales_log.csv"
if not os.path.exists(FILE):
    print("No sales yet. Run: python log_sales.py")
    exit()
with open(FILE) as f:
    rows = list(csv.DictReader(f))
print(f"\n=== VILLA TUNA - SAVINGS REPORT ===")
print(f"Days logged: {len(rows)}")
total_rev = sum(float(r['revenue']) for r in rows)
total_waste = sum(float(r['waste_kg']) for r in rows)
print(f"Total Revenue: P{total_rev:,.0f}")
print(f"Total Waste: {total_waste:.1f} kg")
print(f"Avg Waste / Day: {total_waste/len(rows):.1f} kg")
print(f"\nWaste by Item:")
from collections import Counter
c = Counter(r['waste_item'] for r in rows)
for item, count in c.most_common():
    print(f"  {item}: {count} times")
print(f"\nFor Defense: If waste drops from 5kg to 2kg/day,")
print(f"you save ~3kg x P150 = P450/day = P13,500/month")
print(f"====================================\n")
