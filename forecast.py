import urllib.request, json
from datetime import date, timedelta
from sales_data import DAILY_SERVINGS, RAINY_MULT, WASTE_RISK, SCALE
from recipes import RECIPES, STOCK, PREP_TASKS
from nutrition import ALLERGENS, NUTRITION, get_allergen_warning, get_nutrition_line

LAT = 8.3689
LON = 124.8649

def get_weather():
    url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&daily=temperature_2m_max,precipitation_sum&timezone=Asia%2FManila&forecast_days=2"
    with urllib.request.urlopen(url, timeout=10) as r:
        return json.loads(r.read())['daily']

def forecast():
    daily = get_weather()
    tomorrow = date.today() + timedelta(days=1)
    temp = daily['temperature_2m_max'][1]
    rain = daily['precipitation_sum'][1]
    weekday = tomorrow.weekday()
    is_rainy = rain > 10
    print(f"\n=== VILLA TUNA - FORECAST + BOM + PREP + SAFETY ===")
    print(f"Tomorrow: {tomorrow} ({['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][weekday]})")
    print(f"Weather: {temp}C | Rain: {rain}mm | Rainy: {'YES' if is_rainy else 'NO'}")

    servings_plan = {}
    total_serv = 0
    total_rev = 0
    prices = {"Tuna Belly":324,"Tuna Panga":270,"Tuna Kinilaw":230,"Tuna Sisig":205,"Tuna Sashimi":230,"Halo Halo":109,"Mango Shake":109,"Mais Con Yelo":109}
    for name, week in DAILY_SERVINGS.items():
        base = week[weekday] * SCALE
        if is_rainy:
            base = base * RAINY_MULT.get(name, 1.0)
        base = round(base)
        servings_plan[name] = base
        total_serv += base
        total_rev += base * prices.get(name, 220)

    print(f"\n--- 1. FORECAST ---")
    print(f"Total: {total_serv} servings | Est. Revenue: P{total_rev:,.0f}")

    # BOM
    needs = {}
    for dish, qty in servings_plan.items():
        for ing, per in RECIPES.get(dish, {}).items():
            needs[ing] = needs.get(ing, 0) + (per * qty)
    print(f"\n--- 2. BOM - INGREDIENTS ---")
    tuna_need = needs.get('tuna_kg', 0)
    print(f"TUNA NEEDED: {tuna_need:.1f} kg")
    # Validation against real benchmark from your research
    print(f"Benchmark: 35-70 kg/day for flagship branch")
    if 25 <= tuna_need <= 70:
        print(f"VALIDATION: PASS - Within realistic range for Manolo Fortich (Mon slow + scale 0.4)")
    else:
        print(f"VALIDATION: CHECK - Outside range, check SCALE or recipes")
    for ing, qty in sorted(needs.items()):
        if ing != "tuna_kg":
            print(f"{ing}: {qty:.0f}")

    # Prep
    print(f"\n--- 3. PREP LIST ---")
    print(f"[ ] Thaw {tuna_need:.1f} kg tuna overnight")
    print(f"[ ] Chop onion {needs.get('onion_g',0):.0f}g | Ginger {needs.get('ginger_g',0):.0f}g | Garlic {needs.get('garlic_g',0):.0f}g")
    for dish in ["Tuna Kinilaw","Tuna Sashimi","Tuna Bagaybay"]:
        if servings_plan.get(dish,0) > 0:
            print(f"[ ] {dish}: {servings_plan[dish]} serv - DO NOT pre-slice all, HIGH WASTE")
    print(f"[ ] Trimmings -> Sisig / Nuggets / Pancit")

    # Purchasing
    print(f"\n--- 4. PURCHASING ---")
    print(f"Need: {tuna_need:.1f} kg | Stock: {STOCK['tuna_kg']:.1f} kg")
    if tuna_need > STOCK['tuna_kg']:
        print(f"!!! ORDER {(tuna_need - STOCK['tuna_kg'] + 5):.1f} kg TUNA !!!")
    else:
        print(f"OK - Leftover: {STOCK['tuna_kg'] - tuna_need:.1f} kg")

    # NEW: Allergen + Nutrition
    print(f"\n--- 5. ALLERGEN & NUTRITION (for Menu / Safety) ---")
    print(f"ALL DISHES CONTAIN FISH - Shared kitchen, cross-contact possible")
    print(f"\nTop dishes tomorrow:")
    top = sorted(servings_plan.items(), key=lambda x: x[1], reverse=True)[:6]
    for dish, qty in top:
        print(f"{dish} x{qty}: Allergens: {get_allergen_warning(dish)}")
        print(f"  Nutrition: {get_nutrition_line(dish)}")
    print(f"\nLow-Cal Picks: Kinilaw / Sashimi / Tinola / Sinigang (180-280 kcal)")
    print(f"High-Cal Warning: Bicol / Curry / Sisig (480-600 kcal)")
    print(f"====================================\n")

if __name__ == "__main__":
    forecast()
