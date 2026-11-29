import sales_data, datetime
from bom import BOM
tomorrow = datetime.date.today() + datetime.timedelta(days=1)
idx = tomorrow.weekday()
base = None
for name in dir(sales_data):
    v = getattr(sales_data, name)
    if isinstance(v, dict) and v and isinstance(list(v.values())[0], list) and len(list(v.values())[0]) == 7:
        base = v
        break
need = sum(max(1, round(lst[idx]*0.4)) * BOM.get(dish, {"tuna": 0.15})["tuna"] for dish, lst in base.items() if lst[idx] > 0)
print(f"Tomorrow ({tomorrow.strftime('%A')}): Need {need:.1f}kg tuna")
try:
    have = float(input("How many kg tuna in freezer now? "))
except:
    have = 0
left = have - need
print(f"")
print(f"Have: {have:.1f}kg | Need: {need:.1f}kg | Left after tomorrow: {left:.1f}kg")
if left < 0:
    print(f"⚠️ SHORT by {-left:.1f}kg - ORDER NOW!")
elif left < 10:
    print(f"⚠️ LOW - Order soon, only {left:.1f}kg buffer")
else:
    print(f"✅ SAFE - No need to order")
