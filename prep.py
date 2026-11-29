import sales_data, datetime
from bom import BOM
tomorrow = datetime.date.today() + datetime.timedelta(days=1)
idx = tomorrow.weekday()
day = tomorrow.strftime("%A")
print(f"=== TOMORROW PREP LIST {tomorrow} ({day}) ===")
base = None
for name in dir(sales_data):
    v = getattr(sales_data, name)
    if isinstance(v, dict) and v and isinstance(list(v.values())[0], list) and len(list(v.values())[0]) == 7:
        base = v
        break
total_tuna = 0
for dish, lst in base.items():
    serv = max(1, round(lst[idx] * 0.4)) if lst[idx] > 0 else 0
    if serv == 0: continue
    need = serv * BOM.get(dish, {"tuna": 0.15})["tuna"]
    total_tuna += need
    print(f"{dish}: {serv} -> Thaw {need:.1f}kg")
print(f"")
print(f"TOTAL TUNA TO THAW: {total_tuna:.1f}kg")
