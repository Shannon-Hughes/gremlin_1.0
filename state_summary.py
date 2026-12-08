from datetime import datetime
import db
from memory import memory_context, profile

def get_profile_summary():
    parts = []

    name = profile.get_name_db()
    preferred_tone = profile.get_preferred_tone_db()
    default_day_boundary = profile.get_default_day_boundary_db()

    if name:
        parts.append(f"Name: {name}")
    if preferred_tone:
        parts.append(f"Preferred tone: {preferred_tone}")
    if default_day_boundary is not None:
        parts.append(f"Default day boundary: {default_day_boundary}")

    return "\n".join(parts) if parts else "Profile: none"

def get_memory_summary(limit=5):
    return memory_context.format_memory_block(limit)


def get_full_context_block():
    parts = [
        get_state_summary(),
        get_profile_summary(),
        get_memory_summary(),
    ]
    return "\n\n".join(parts)

def get_assigned_task_summary():
    task = db.get_assigned_task_db()
    if not task:
        return "Assigned task: none"

    return f"Assigned task: {task['text']} (status: {task['status']})"


def get_open_task_count_summary():
    tasks = db.get_open_tasks_db()
    return f"Open tasks: {len(tasks)}"


def get_today_alerts_summary():
    today = datetime.now().strftime("%Y-%m-%d")
    alerts = db.get_today_alerts_db(today)

    if not alerts:
        return "Today's alerts: none"

    lines = ["Today's alerts:"]
    for alert in alerts:
        lines.append(f"- {alert['text']}")
    return "\n".join(lines)


def get_upcoming_alerts_summary(limit=3):
    today = datetime.now().strftime("%Y-%m-%d")
    alerts = db.get_upcoming_alerts_db(today)

    if not alerts:
        return "Upcoming alerts: none"

    lines = ["Upcoming alerts:"]
    for alert in alerts[:limit]:
        lines.append(f"- {alert['alert_date']}: {alert['text']}")
    return "\n".join(lines)


def get_state_summary():
    parts = [
        get_assigned_task_summary(),
        get_open_task_count_summary(),
        get_today_alerts_summary(),
        get_upcoming_alerts_summary()
    ]
    return "\n\n".join(parts)