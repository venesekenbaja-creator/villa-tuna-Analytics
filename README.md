# Villa Tuna Analytics - Manolo Fortich
Forecast + BOM + Prep + Purchasing + Waste tracking.
For small restaurant, manual logbook, no POS.

## Demo
python forecast.py
python log_sales.py
python report.py

## V1 - Built
1. Forecast - Mon-Sun x 0.4 + Open-Meteo weather. Rainy = Soups UP, Raw DOWN.
2. BOM - Ex: Kinilaw 0.20kg tuna + 30ml vinegar + 20g onion. Total ~34kg Mon, validated vs 35-70kg benchmark.
3. Prep List - Thaw, chop, DO NOT pre-slice Kinilaw/Sashimi.
4. Purchasing - If need > stock 15kg, ORDER alert + 5kg buffer.
5. Sales + Waste Log - sales_log.csv. 5kg to 2kg waste = P450/day = P13,500/month.
6. Allergen + Nutrition - All = Fish. Bicol = Crustacean, Sisig = Egg/Wheat, BBQ = Dairy. Kinilaw 210kcal, Bicol 540kcal.

## V2 - Future Work
- Labor & Shift / Prime Cost
- POS Integration
- Role-Based Access (Owner vs Cook)
