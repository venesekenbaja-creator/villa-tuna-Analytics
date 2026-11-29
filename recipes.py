# Villa Tuna - Recipe BOM (Bill of Materials)
# Per 1 SERVING - adjust after talking to cook

RECIPES = {
    "Tuna Belly": {"tuna_kg": 0.25, "calamansi_g": 30, "soy_ml": 15, "onion_g": 20},
    "Tuna Panga": {"tuna_kg": 0.35, "calamansi_g": 50, "soy_ml": 20, "onion_g": 20},
    "Tuna Kinilaw": {"tuna_kg": 0.20, "vinegar_ml": 30, "onion_g": 20, "ginger_g": 10, "calamansi_g": 20},
    "Tuna Sisig": {"tuna_kg": 0.18, "onion_g": 30, "chili_g": 10, "calamansi_g": 15, "mayo_g": 20},
    "Tuna Sashimi": {"tuna_kg": 0.20, "soy_ml": 20, "wasabi_g": 5, "calamansi_g": 10},
    "Tuna Bagaybay": {"tuna_kg": 0.20, "vinegar_ml": 25, "onion_g": 15, "ginger_g": 10},
    "Tuna Tinola": {"tuna_kg": 0.20, "papaya_g": 80, "malunggay_g": 20, "ginger_g": 15, "onion_g": 20},
    "Tuna Sinigang": {"tuna_kg": 0.20, "sampalok_g": 20, "kangkong_g": 40, "radish_g": 30, "tomato_g": 30},
    "Tuna Pancit": {"tuna_kg": 0.10, "noodles_g": 100, "cabbage_g": 40, "carrot_g": 20, "soy_ml": 15},
    "Tuna Dynamite": {"tuna_kg": 0.12, "chili_g": 40, "cheese_g": 20, "wrapper_pc": 2},
    "Tuna Barbecue": {"tuna_kg": 0.20, "bbq_sauce_ml": 30, "calamansi_g": 15},
    "Tuna Garlic": {"tuna_kg": 0.20, "garlic_g": 25, "butter_g": 15},
    "Tuna Tapa": {"tuna_kg": 0.18, "soy_ml": 20, "sugar_g": 10, "garlic_g": 15},
    "Tuna Curry": {"tuna_kg": 0.20, "coconut_ml": 80, "curry_g": 15, "potato_g": 40},
    "Tuna Sweet and Sour": {"tuna_kg": 0.20, "pineapple_g": 40, "bellpepper_g": 30, "vinegar_ml": 15},
    "Tuna Panga Paksiw": {"tuna_kg": 0.30, "vinegar_ml": 40, "ginger_g": 15, "onion_g": 20},
    "Tuna Bicol Express": {"tuna_kg": 0.20, "coconut_ml": 80, "chili_g": 20, "bagoong_g": 10},
    "Tuna Nuggets": {"tuna_kg": 0.15, "flour_g": 30, "egg_pc": 0.5, "breadcrumbs_g": 20},
    "Crispy Salmon Belly": {"tuna_kg": 0.20, "flour_g": 30, "garlic_g": 10},
    "Tuna Grilled Salmon Belly": {"tuna_kg": 0.22, "calamansi_g": 30, "soy_ml": 15},
    "Tuna Pakbet": {"tuna_kg": 0.10, "ampalaya_g": 30, "eggplant_g": 40, "bagoong_g": 10, "tomato_g": 20},
    "Tuna Kebab": {"tuna_kg": 0.18, "bellpepper_g": 20, "onion_g": 20, "soy_ml": 10},
    "Tuna Buntot Paksiw": {"tuna_kg": 0.30, "vinegar_ml": 40, "ginger_g": 15},
    "Halo Halo": {"halo_mix_g": 150, "milk_ml": 80, "ice_g": 200, "sugar_ml": 30},
    "Mango Shake": {"mango_g": 150, "milk_ml": 100, "ice_g": 150, "sugar_g": 20},
    "Mais Con Yelo": {"corn_g": 120, "milk_ml": 80, "ice_g": 200, "sugar_ml": 30},
}

# Current stock in Manolo Fortich - CHANGE THIS to real stock
STOCK = {
    "tuna_kg": 15.0,
    "onion_g": 2000,
    "calamansi_g": 1500,
    "vinegar_ml": 3000,
    "ginger_g": 800,
    "garlic_g": 1000,
}

# Prep instructions per dish type
PREP_TASKS = {
    "Tuna Kinilaw": "Slice raw - prep 30 mins before serving, keep chilled",
    "Tuna Sashimi": "Slice raw - prep 30 mins before serving, keep chilled",
    "Tuna Bagaybay": "Slice raw - prep 30 mins before serving",
    "Tuna Panga": "Thaw overnight, grill to order",
    "Tuna Belly": "Thaw overnight, grill to order",
    "Tuna Tinola": "Prep soup base in morning, add tuna to order",
    "Tuna Sinigang": "Prep soup base in morning, add tuna to order",
}
