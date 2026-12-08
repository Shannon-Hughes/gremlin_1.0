import db
from datetime import datetime


def add_meal(name, notes=None):
    if not isinstance(name, str) or not name.strip():
        return False

    today = datetime.now().strftime("%Y-%m-%d")
    clean_name = name.strip()
    clean_notes = notes.strip() if isinstance(notes, str) and notes.strip() else None

    db.add_meal_db(clean_name, clean_notes, today)
    return True


def view_meals():
    meals = db.get_all_meals_db()

    if not meals:
        return "No meals found. Suspicious."

    return "\n".join(format_meal(meal) for meal in meals)


def format_meal(meal):
    lines = [f"- {meal['id']}: {meal['name']} ({meal['created_at']})"]
    if meal.get("notes"):
        lines.append(f"  Notes: {meal['notes']}")
    return "\n".join(lines)

def meal_id_exists(meal_id):
    return db.get_meal_by_id_db(meal_id) is not None

def add_meal_ingredient(meal_id, ingredient, quantity=None, unit=None):
    meal_exists = meal_id_exists(meal_id)
    if not meal_exists:
        return False

    if not isinstance(ingredient, str) or not ingredient.strip():
        return False

    clean_ingredient = ingredient.strip()
    clean_unit = unit.strip() if isinstance(unit, str) and unit.strip() else None

    if quantity is not None:
        try:
            quantity = float(quantity)
        except (ValueError, TypeError):
            return False

    db.add_meal_ingredient_db(meal_id, clean_ingredient, quantity, clean_unit)
    return True

def view_meal_details(meal_id):
    meal = db.get_meal_by_id_db(meal_id)
    if not meal:
        return "Meal not found."

    ingredients = db.get_meal_ingredients_db(meal_id)

    lines = [
        f"{meal['name']} ({meal['created_at']})"
    ]

    if meal.get("notes"):
        lines.append(f"Notes: {meal['notes']}")

    if ingredients:
        lines.append("\nIngredients:")
        for item in ingredients:
            line = f"- [{item['id']}] {item['ingredient']}"

            details = []

            if item["quantity"] is not None:
                qty = item["quantity"]
                if isinstance(qty, float) and qty.is_integer():
                    qty = int(qty)
                details.append(str(qty))

            if item["unit"]:
                details.append(item["unit"])

            if details:
                line += f" ({' '.join(details)})"

            lines.append(line)
    else:
        lines.append("\nNo ingredients yet. Suspicious.")

    return "\n".join(lines)

def delete_meal_ingredient(ingredient_id):
    if not isinstance(ingredient_id, int):
        return False
    return db.delete_meal_ingredient_db(ingredient_id)