from prices import PRICES
import sales_data, datetime
tomorrow = datetime.date.today() + datetime.timedelta(days=1)
idx = tomorrow.weekday()
day = tomorrow.strftime("%A")
print(f"=== EXPECTED REVENUE {tomorrow} ({day}) ===")
base = None
for name in dir(sales_data):
    v = getattr(sales_data, name)
    if isinstance(v, dict) and v and isinstance(list(v.values())[0], list) and len(list(v.values())[0]) == 7:
        base = v
        break
total = 0
for dish, lst in base.items():
    serv = lst[idx]
    price = PRICES.get(dish, 0)
    if price == 0:
        for k, pr in PRICES.items():
            if dish.replace("Tuna ","") in k or k.replace("Tuna ","") in dish:
                price = pr
                break
    rev = serv * price
    total += rev
    print(f"{dish}: {serv} x P{price} = P{rev:,}")
manolo = int(total * 0.4)
print(f"")
print(f"Manila Flagship Total: P{total:,}")
print(f"Manolo Fortich (x0.4): P{manolo:,}")
print(f"Breakeven: P29,000")
if manolo >= 29000:
    print(f"ABOVE by P{manolo-29000:,}")
else:
    print(f"BELOW by P{29000-manolo:,}")
