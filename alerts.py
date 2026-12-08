import db
import re
from datetime import datetime


def alert_id_exists(alert_id):
    alerts_list = db.get_all_alerts_db()
    return any(alert["id"] == alert_id for alert in alerts_list)

def valid_alert_date(alert_date):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", alert_date):
        return False
    try:
        datetime.strptime(alert_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def view_current_alerts_db():
    current_alerts = db.get_all_active_alerts_db()
    return "\n".join(format_alert(alert) for alert in current_alerts) if current_alerts else "No current alerts found."

def cleanup_old_alerts_db():
    today = datetime.now().strftime("%Y-%m-%d")
    expired_alerts = db.get_expired_alerts_db(today)
    for alert in expired_alerts:
        db.update_alert_status_db(alert["id"], "inactive")
    return len(expired_alerts)

def add_alert_db(alert_date, text):
    if not valid_alert_date(alert_date):
        return False
    if not isinstance(text, str) or not text.strip():
        return False
    db.add_alert_db(alert_date, text.strip())
    return True

def view_past_alerts_db():
    past_alerts = db.get_past_alerts_db()
    return "\n".join(format_alert(alert) for alert in past_alerts) if past_alerts else "No past alerts found."

#def dismiss_alert_db(alert_id):
#    if not isinstance(alert_id, int):
#        return False
#    return db.update_alert_status_db(alert_id, "inactive")

def update_alerts_db(alert_id, new_status):
    valid_statuses = ("active", "inactive")
    if not isinstance(alert_id, int):
        return False
    if new_status not in valid_statuses:
        return False
    #if new_status != "active":
    #    return False
    #Do I want to allow reactivating an alert? Maybe not, but for now I'll allow it.
    return db.update_alert_status_db(alert_id, new_status)

def format_alert(alert):
    return f"ID: {alert['id']} | Date: {alert['alert_date']} | Text: {alert['text']}"

def today_summary_alerts_db():
    today = datetime.now().strftime("%Y-%m-%d")
    removed_count = cleanup_old_alerts_db()
    today_alerts = db.get_today_alerts_db(today)
    upcoming_alerts = db.get_upcoming_alerts_db(today)
    
    summary_lines = [f"{removed_count} expired alerts archived. \n"]

    if today_alerts:
        summary_lines.append("Today's Alerts: ")
        for alert in today_alerts:
            summary_lines.append(f"- {alert['text']}")

    else:
        summary_lines.append("No alerts for today. \n")
    
    upcoming_to_show = upcoming_alerts[:5]  # Show only the next 5 upcoming alerts
    
    if upcoming_to_show:
        summary_lines.append("\n Upcoming Alerts:")
        for alert in upcoming_to_show:
            summary_lines.append(f"- {alert['alert_date']}: {alert['text']}")

    else:
        summary_lines.append("No upcoming alerts. \n")
    return "\n".join(summary_lines)