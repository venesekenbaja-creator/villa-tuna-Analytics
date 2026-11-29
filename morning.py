import sales_data, datetime
from bom import BOM
from prices import PRICES

tomorrow = datetime.date.today() + datetime.timedelta(days=1)
idx = tomorrow.weekday()
day = tomorrow.strftime("%A")

print(f"=== MORNING CHECK - {tomorrow} ({day}) ===")
print(f"Manolo Fortich - Villa Tuna")
print(f"")

# Find sales dict
base = None
for name in dir(sales_data):
    v = getattr(sales_data, name)
    if isinstance(v, dict) and v and isinstance(list(v.values())[0], list) and len(list(v.values())[0]) == 7:
        base = v
        break

# 1. PREP + 2. REVENUE
total_tuna = 0
total_rev = 0
total_serv = 0
for dish, lst in base.items():
    serv = max(1, round(lst[idx] * 0.4)) if lst[idx] > 0 else 0
    if serv == 0: continue
    tuna_need = serv * BOM.get(dish, {"tuna": 0.15})["tuna"]
    total_tuna += tuna_need
    total_serv += serv
    price = PRICES.get(dish, 0)
    total_rev += serv * price

print(f"1. THAW: {total_tuna:.1f}kg tuna for {total_serv} orders")
print(f"   Top: Tuna Panga, Tuna Belly, Tuna Panga Paksiw")
print(f"")

# 2. STOCK
try:
    have = float(input("How many kg tuna in freezer now? "))
except:
    have = 0
left = have - total_tuna
print(f"")
print(f"2. STOCK: Have {have:.1f}kg | Need {total_tuna:.1f}kg | Left {left:.1f}kg")
if left < 0:
    print(f"   ⚠️ SHORT by {-left:.1f}kg - ORDER NOW!")
elif left < 10:
    print(f"   ⚠️ LOW - Order soon, only {left:.1f}kg buffer")
else:
    print(f"   ✅ SAFE - No need to order")
print(f"")

# 3. MONEY
print(f"3. MONEY: Should make P{total_rev:,} today")
print(f"   Breakeven: P29,000")
if total_rev >= 29000:
    print(f"   ✅ ABOVE by P{total_rev-29000:,}")
else:
    print(f"   ❌ BELOW by P{29000-total_rev:,}")

print(f"")
print(f"=== DONE - Good morning! ===")
