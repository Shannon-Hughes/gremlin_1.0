import db

def get_profile_db():
    return db.get_profile_db()

def update_profile_db(
    name=None,
    birthday=None,
    preferred_tone=None,
    dietary_notes=None,
    meal_style=None,
    default_day_boundary=None,
    notes=None
):
    current_profile = get_profile_db() or {
        "name": None,
        "birthday": None,
        "preferred_tone": None,
        "dietary_notes": None,
        "meal_style": None,
        "default_day_boundary": None,
        "notes": None
    }

    updated_name = name if name is not None else current_profile["name"]
    updated_birthday = birthday if birthday is not None else current_profile["birthday"]
    updated_preferred_tone = preferred_tone if preferred_tone is not None else current_profile["preferred_tone"]
    updated_dietary_notes = dietary_notes if dietary_notes is not None else current_profile["dietary_notes"]
    updated_meal_style = meal_style if meal_style is not None else current_profile["meal_style"]
    if default_day_boundary is not None:
        try:
            default_day_boundary = int(default_day_boundary)
            if not (0 <= default_day_boundary <= 23):
                return False
        except (ValueError, TypeError):
            return False
    updated_default_day_boundary = (
        default_day_boundary if default_day_boundary is not None else current_profile["default_day_boundary"]
    )        
    updated_notes = notes if notes is not None else current_profile["notes"]

    return db.upsert_profile_db(
        name=updated_name,
        birthday=updated_birthday,
        preferred_tone=updated_preferred_tone,
        dietary_notes=updated_dietary_notes,
        meal_style=updated_meal_style,
        default_day_boundary=updated_default_day_boundary,
        notes=updated_notes
    )

def get_name_db():
    profile = get_profile_db()
    return profile["name"] if profile else None

def get_birthday_db():
    profile = get_profile_db()
    return profile["birthday"] if profile else None

def get_preferred_tone_db():
    profile = get_profile_db()
    return profile["preferred_tone"] if profile else None

def get_dietary_notes_db():
    profile = get_profile_db()
    return profile["dietary_notes"] if profile else None

def get_meal_style_db():
    profile = get_profile_db()
    return profile["meal_style"] if profile else None

def get_default_day_boundary_db():
    profile = get_profile_db()
    return profile["default_day_boundary"] if profile else None

def get_notes_db():
    profile = get_profile_db()
    return profile["notes"] if profile else None