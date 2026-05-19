import json


def calculate_calories(weight, goal):

    if goal == "Weight Loss":
        return weight * 22

    elif goal == "Muscle Gain":
        return weight * 30

    elif goal == "Healthy":
        return weight * 25

    elif goal == "Thyroid Care":
        return weight * 24

    return weight * 24


def generate_weekly_plan(region, goal, diet):

    with open("meals.json") as f:
        meals = json.load(f)

    region_data = meals.get(region, {})

    goal_data = region_data.get(goal, {})

    if diet == "veg":
        diet_data = goal_data.get("Veg", {})

    elif diet == "nonveg":
        diet_data = goal_data.get("Non-Veg", {})

    else:
        veg = goal_data.get("Veg", {})
        nonveg = goal_data.get("Non-Veg", {})

        merged = {}

        for day in veg:
            merged[day] = {
                "Breakfast": veg[day].get("Breakfast"),
                "Lunch": nonveg.get(day, {}).get("Lunch", veg[day].get("Lunch")),
                "Dinner": veg[day].get("Dinner"),
                "Snack": veg[day].get("Snack", "Fruit")
            }

        diet_data = merged

    return diet_data