# generate_realistic_recipes.py
import csv
import random

# List of 24 ingredients
ingredients_list = [
    "Bean", "Bellpepper", "Brinjal", "Broccoli", "Cabbage", "Capsicum",
    "Carrot", "Cauliflower", "Chili", "Cucumber", "Custard apple", "Dates",
    "Dragon", "Egg", "Garlic", "Green Lemon", "Jackfruit", "Okra", "Onion",
    "Peanut", "Raddish", "Sweet Potato", "Tomato", "White Mushroom"
]

# Logical ingredient combinations for realistic recipes
recipe_combinations = [
    ["Carrot", "Cabbage", "Capsicum"],
    ["Egg", "Onion", "Tomato"],
    ["Broccoli", "Garlic", "Bellpepper"],
    ["Brinjal", "Chili", "Onion"],
    ["Okra", "Tomato", "Garlic"],
    ["Sweet Potato", "Carrot", "Peanut"],
    ["Bean", "Capsicum", "Onion"],
    ["Cauliflower", "Carrot", "Chili"],
    ["Jackfruit", "Garlic", "Onion"],
    ["Cucumber", "Tomato", "Green Lemon"],
    ["Egg", "Spinach" if "Spinach" in ingredients_list else "Bellpepper", "Onion"],
    ["White Mushroom", "Garlic", "Bellpepper"],
    ["Dragon", "Custard apple", "Dates"],
    ["Raddish", "Carrot", "Cabbage"],
    ["Peanut", "Green Lemon", "Chili"]
]

# Recipe types
recipe_types = ["Stir Fry", "Curry", "Salad", "Soup", "Omelette", "Masala", "Grilled", "Roast"]

recipes = []

# Generate recipes based on combinations
for combo in recipe_combinations:
    recipe_name = f"{combo[0]} {random.choice(recipe_types)}"
    recipes.append([recipe_name, ",".join(combo)])

# Optionally, create some additional recipes with random but reasonable combinations
for _ in range(20):
    num_ingredients = random.randint(2, 4)
    combo = random.sample(ingredients_list, num_ingredients)
    recipe_name = f"{combo[0]} {random.choice(recipe_types)}"
    recipes.append([recipe_name, ",".join(combo)])

# Save to CSV
with open("recipes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "ingredients"])
    writer.writerows(recipes)

print(f"✅ recipes.csv generated successfully with {len(recipes)} realistic recipes!")
