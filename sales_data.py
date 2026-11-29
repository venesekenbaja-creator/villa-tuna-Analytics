# Villa Tuna - ESTIMATED BASELINE (from research)
# Pattern is real, numbers need 1-week calibration in Manolo Fortich
# Format: [Mon, Tue, Wed, Thu, Fri, Sat, Sun] in SERVINGS

DAILY_SERVINGS = {
    "Tuna Belly": [35, 38, 42, 45, 60, 75, 80],
    "Tuna Tinola": [25, 28, 30, 32, 40, 50, 55],
    "Tuna Kinilaw": [22, 24, 25, 28, 45, 55, 50],
    "Tuna Sisig": [30, 32, 35, 40, 58, 65, 60],
    "Tuna Pancit": [18, 20, 22, 25, 35, 48, 52],
    "Tuna Bagaybay": [12, 14, 15, 18, 28, 32, 30],
    "Tuna Dynamite": [20, 22, 24, 26, 42, 48, 45],
    "Tuna Barbecue": [25, 26, 28, 30, 45, 55, 58],
    "Tuna Garlic": [15, 16, 18, 20, 30, 38, 40],
    "Tuna Tapa": [18, 20, 20, 22, 28, 35, 38],
    "Tuna Curry": [10, 12, 12, 14, 20, 25, 28],
    "Tuna Sashimi": [14, 15, 16, 18, 30, 38, 35],
    "Tuna Sweet and Sour": [15, 16, 18, 20, 28, 36, 40],
    "Tuna Panga Paksiw": [12, 14, 15, 16, 22, 30, 34],
    "Tuna Bicol Express": [14, 15, 16, 18, 26, 32, 35],
    "Tuna Nuggets": [20, 22, 24, 25, 35, 45, 50],
    "Crispy Salmon Belly": [16, 18, 20, 22, 32, 42, 45],
    "Tuna Sinigang": [20, 22, 25, 26, 35, 45, 50],
    "Tuna Grilled Salmon Belly": [18, 20, 22, 24, 34, 44, 48],
    "Tuna Pakbet": [10, 12, 12, 14, 18, 24, 28],
    "Tuna Kebab": [12, 14, 15, 16, 25, 30, 32],
    "Tuna Panga": [28, 30, 32, 35, 48, 60, 65],
    "Tuna Buntot Paksiw": [8, 10, 10, 12, 16, 22, 25],
    "Halo Halo": [15, 18, 20, 22, 30, 45, 50],
    "Mango Shake": [22, 25, 28, 30, 42, 55, 60],
    "Mais Con Yelo": [12, 14, 15, 16, 24, 35, 40],
}

# How each category reacts to RAIN - from your screenshots
# 1.0 = no change, 0.5 = half, 1.8 = almost double
RAINY_MULT = {
    "Tuna Belly": 0.70, "Tuna Tinola": 1.65, "Tuna Kinilaw": 0.60,
    "Tuna Sisig": 1.10, "Tuna Pancit": 1.15, "Tuna Bagaybay": 1.20,
    "Tuna Dynamite": 1.10, "Tuna Barbecue": 0.75, "Tuna Garlic": 0.95,
    "Tuna Tapa": 1.10, "Tuna Curry": 1.50, "Tuna Sashimi": 0.55,
    "Tuna Sweet and Sour": 1.05, "Tuna Panga Paksiw": 1.40,
    "Tuna Bicol Express": 1.50, "Tuna Nuggets": 1.00,
    "Crispy Salmon Belly": 0.85, "Tuna Sinigang": 1.95,
    "Tuna Grilled Salmon Belly": 0.70, "Tuna Pakbet": 1.15,
    "Tuna Kebab": 0.75, "Tuna Panga": 0.70, "Tuna Buntot Paksiw": 1.50,
    "Halo Halo": 0.20, "Mango Shake": 0.30, "Mais Con Yelo": 0.20,
}

# Waste risk from your screenshot #2
WASTE_RISK = {
    "Tuna Sashimi": "HIGH - 24-48h only",
    "Tuna Kinilaw": "HIGH - 24-48h only",
    "Tuna Bagaybay": "HIGH - 24-48h only",
    "Tuna Panga": "MEDIUM - Trim loss, reuse trimmings",
    "Tuna Belly": "MEDIUM - Trim loss, reuse trimmings",
}

# Manolo Fortich is SMALLER than flagship - scale down
# 1.0 = Manila flagship, 0.4 = Manolo Fortich estimate
# Change this after 1 week of real sales!
SCALE = 0.4
