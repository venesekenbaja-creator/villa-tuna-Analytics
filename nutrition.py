# Villa Tuna - Allergen & Nutrition (Estimated, from research)
# ALL dishes contain FISH - shared kitchen = cross-contact possible

ALLERGENS = {
    "Tuna Kinilaw": ["Fish", "Soy/Wheat (soy sauce)"],
    "Tuna Sashimi": ["Fish", "Soy/Wheat (soy sauce)"],
    "Tuna Belly": ["Fish", "Soy/Wheat (marinade)"],
    "Tuna Panga": ["Fish", "Soy/Wheat (marinade)"],
    "Tuna Tinola": ["Fish", "Possible Crustacean (patis)"],
    "Tuna Sinigang": ["Fish", "Possible Crustacean (patis)"],
    "Tuna Sisig": ["Fish", "Soy/Wheat", "Egg (mayo)"],
    "Tuna Dynamite": ["Fish", "Wheat (wrapper)", "Egg (batter)"],
    "Tuna Nuggets": ["Fish", "Wheat (breading)", "Egg (batter)"],
    "Tuna Bicol Express": ["Fish", "Crustacean (bagoong)", "Coconut"],
    "Tuna Pakbet": ["Fish", "Crustacean (bagoong)"],
    "Tuna BBQ": ["Fish", "Soy/Wheat", "Dairy (butter)"],
    "Tuna Tapa": ["Fish", "Soy/Wheat"],
    "Tuna Garlic": ["Fish", "Soy/Wheat", "Dairy (butter)"],
    "Tuna Pancit": ["Fish", "Wheat (noodles)", "Egg", "Possible Shrimp/Oyster sauce"],
    "Tuna Curry": ["Fish", "Coconut"],
    "Halo Halo": ["Fish (cross-contact)", "Dairy (milk/ice cream)"],
    "Mais Con Yelo": ["Fish (cross-contact)", "Dairy (milk)"],
    "Mango Shake": ["Fish (cross-contact)", "Dairy (milk)"],
}

# Per serving - kcal, protein_g, fat_g, carbs_g, category
NUTRITION = {
    "Tuna Kinilaw": (210, 32, 3, 7, "LOW-CAL HIGH-PROTEIN"),
    "Tuna Sashimi": (210, 32, 3, 7, "LOW-CAL HIGH-PROTEIN"),
    "Tuna Tinola": (250, 32, 6, 12, "LOW-CAL HIGH-PROTEIN"),
    "Tuna Sinigang": (250, 32, 6, 12, "LOW-CAL HIGH-PROTEIN"),
    "Tuna Belly": (370, 41, 17, 6, "MODERATE - Omega-3"),
    "Tuna Panga": (370, 41, 17, 6, "MODERATE - Omega-3"),
    "Tuna Bicol Express": (540, 32, 37, 15, "HIGH-CAL - Coconut"),
    "Tuna Curry": (540, 32, 37, 15, "HIGH-CAL - Coconut"),
    "Tuna Sisig": (515, 28, 31, 27, "HIGH-CAL - Fried/Mayo"),
    "Tuna Dynamite": (515, 28, 31, 27, "HIGH-CAL - Fried/Mayo"),
    "Tuna Nuggets": (515, 28, 31, 27, "HIGH-CAL - Fried/Mayo"),
    "Tuna Pancit": (400, 25, 15, 35, "MODERATE"),
    "Halo Halo": (350, 5, 8, 65, "DESSERT"),
    "Mango Shake": (280, 4, 5, 55, "DESSERT"),
    "Mais Con Yelo": (320, 4, 6, 60, "DESSERT"),
}

def get_allergen_warning(dish):
    allergens = ALLERGENS.get(dish, ["Fish"])
    return ", ".join(allergens)

def get_nutrition_line(dish):
    if dish in NUTRITION:
        kcal, prot, fat, carbs, cat = NUTRITION[dish]
        return f"{kcal} kcal | P{prot}g | F{fat}g | C{carbs}g | {cat}"
    return "No data - estimate 350 kcal"
