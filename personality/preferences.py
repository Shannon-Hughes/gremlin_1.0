DEFAULT_PREFERENCES = {
    "bluntness": 0.7,
    "playfulness": 0.8,
    "structure": 0.7,
    "gentleness": 0.4,
    "chaos_tolerance": 0.8,
    "initiative": 0.6,
}

_preferences = dict(DEFAULT_PREFERENCES)

def get_preferences():
    return dict(_preferences)

def get_preference(name):
    return _preferences.get(name)

def update_preference(name, value):
    if name not in _preferences:
        return False
    if not isinstance(value, (int, float)) or not (0.0 <= value <= 1.0):
        return False
    _preferences[name] = round(float(value), 2)
    return True

def get_preferences_summary():
    lines = ["Preferences:"]
    for key, value in _preferences.items():
        lines.append(f"  {key}: {value}")
    return "\n".join(lines)