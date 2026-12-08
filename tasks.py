from datetime import datetime, timedelta
import re
import db


# Function to check if a task with the given ID exists in the database.
def task_id_exists(task_id):
    tasks_list = db.get_all_tasks_db()
    return any(task["id"] == task_id for task in tasks_list)

# Function to update the status of a task.
def update_task_status_db(task_id, new_status):
    valid_statuses = ("not started", "in progress", "completed")

    if not isinstance(task_id, int):
        return False

    if new_status not in valid_statuses:
        return False
    
    if new_status == "completed":
        date_completed = datetime.now().strftime("%Y-%m-%d")
    
    else:
        date_completed = None

    return db.update_task_status_db(task_id, new_status, date_completed)

# Function to assign a task.
def assign_task_db(task_id):
    if not isinstance(task_id, int):
        return False
    return db.set_assigned_task_db(task_id)

# Function to view the currently assigned task from the database.
def view_assigned_task_db():
    return db.get_assigned_task_db()

# Function to view all tasks in the database, returning a formatted string of all tasks or a message indicating that no tasks are found if the database is empty.
def view_tasks_db():
    tasks_list = db.get_open_tasks_db()

    completed_task_count = db.get_completed_tasks_number_db()
    
    if not tasks_list:
        return "No tasks found.\nCompleted tasks hidden: " + str(completed_task_count)
    
    return "\n".join(format_task(task) for task in tasks_list) + "\n\nCompleted tasks hidden: " + str(completed_task_count)

def view_all_completed_tasks_db():
    completed_tasks = db.get_all_completed_tasks_db()

    if not completed_tasks:
        return "No completed tasks found."

    return "\n".join(format_task(task) for task in completed_tasks)

def view_recurring_tasks():
    recurring_tasks = db.get_all_recurring_tasks_db()

    if not recurring_tasks:
        return "No recurring tasks found."

    return "\n".join(format_recurring_task(task) for task in recurring_tasks)

# Function to validate if a given date string is in the correct format (YYYY-MM-DD) and represents a valid calendar date, returning True if the date is valid and False otherwise.
def is_valid_date(date_text):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_text):
        return False

    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False

# Function to add a new task to the database, validating the input parameters for date format, text content, pressure and effort levels, and task status, and returning True if the task was successfully added or False if there was an error in the input validation.
def add_task_db(date_added, text, pressure, effort, task_status, due_date=None):
    if not is_valid_date(date_added):
        return False
    
    if due_date is not None and not is_valid_date(due_date):
        return False

    if not text:
        return False

    valid_levels = ("low", "medium", "high")
    valid_statuses = ("not started", "in progress", "completed")

    if pressure not in valid_levels:
        return False

    if effort not in valid_levels:
        return False

    if task_status not in valid_statuses:
        return False
    
    if task_status == "completed":
        date_completed = datetime.now().strftime("%Y-%m-%d")

    else:   
        date_completed = None

    db.add_task_db(date_added, text, pressure, effort, task_status, due_date, date_completed)
    return True

def add_recurring_task(text, pressure, effort, frequency, next_due_date):
    if not text:
        return False

    valid_levels = ("low", "medium", "high")
    valid_frequencies = ("daily", "weekly")

    if pressure not in valid_levels:
        return False

    if effort not in valid_levels:
        return False

    if frequency not in valid_frequencies:
        return False

    if not is_valid_date(next_due_date):
        return False

    db.add_recurring_task_db(text, pressure, effort, frequency, next_due_date)
    return True

# Function to recommend a task from the database based on the user's current mood, scoring tasks according to their pressure, effort, status, and assignment status, and returning the highest-scoring task that is not in the list of excluded task IDs or None if no suitable tasks are found.
def recommend_task_db(user_mood, exclude_task_ids=None):
    if exclude_task_ids is None:
        exclude_task_ids = set()

    tasks = db.get_open_tasks_db()


    tasks = [task for task in tasks if task["id"] not in exclude_task_ids]

    if not tasks:
        return None

    scored_tasks = []

    for task in tasks:
        score = 0

        # Prefer unassigned tasks
        if task["assigned"] == 0:
            score += 2
        else:
            score -= 4 

        # Mood-based scoring
        if user_mood == "motivated":
            if task["pressure"] == "high":
                score += 3
            elif task["pressure"] == "medium":
                score += 2
            elif task["pressure"] == "low":
                score += 1

            if task["effort"] == "high":
                score += 2
            elif task["effort"] == "medium":
                score += 1

            if task["status"] == "not started":
                score += 1
            elif task["status"] == "in progress":
                score += 2

        elif user_mood == "tired":
            if task["effort"] == "low":
                score += 3
            elif task["effort"] == "medium":
                score += 1

            if task["pressure"] == "high":
                score += 1

            if task["status"] == "not started":
                score += 1
            elif task["status"] == "in progress":
                score += 2

        elif user_mood == "chaotic":
            if task["effort"] == "low":
                score += 2
            if task["pressure"] == "medium":
                score += 2
            elif task["pressure"] == "low":
                score += 1

            if task["status"] == "not started":
                score += 2
            elif task["status"] == "in progress":
                score += 1
        

        scored_tasks.append((score, task))

    scored_tasks.sort(key=lambda item: item[0], reverse=True)
    return scored_tasks[0][1]

# Function to format a task dictionary into a readable string format, including all relevant details such as ID, text, date added, pressure, effort, status, due date, completion date, and assignment status.
def format_task(task):
    parts = [
        f"[{task['id']}] {task['text']}",
        f"Added: {task['date_added']}",
        f"Pressure: {task['pressure']}",
        f"Effort: {task['effort']}",
        f"Status: {task['status']}"
    ]

    if task.get("due_date"):
        parts.insert(2, f"Due: {task['due_date']}")

    if task.get("date_completed"):
        parts.append(f"Completed: {task['date_completed']}")

    if task.get("assigned") == 1:
        parts.append("Assigned: yes")

    return " | ".join(parts)

def format_recurring_task(task):
    parts = [
        f"[{task['id']}] {task['text']}",
        f"Pressure: {task['pressure']}",
        f"Effort: {task['effort']}",
        f"Frequency: {task['frequency']}",
        f"Status: {task['status']}",
        f"Next Due: {task['next_due_date']}"
    ]

    if task.get("last_generated"):
        parts.append(f"Last Generated: {task['last_generated']}")

    return " | ".join(parts)

# Function to view completed tasks for a specific date, returning a formatted string or False if none are found.
def view_completed_tasks(target_date):
    completed_tasks = db.get_completed_tasks_db(target_date)

    if not completed_tasks:
        return False


    return "\n".join(format_task(task) for task in completed_tasks)

def generate_due_recurring_tasks(target_date=None):
    if target_date is None:
        target_date = datetime.now().strftime("%Y-%m-%d")

    due_recurring_tasks = db.get_due_recurring_tasks_db(target_date)

    if not due_recurring_tasks:
        return 0

    generated_count = 0

    for recurring_task in due_recurring_tasks:
        db.add_task_db(
            date_added=target_date,
            text=recurring_task["text"],
            pressure=recurring_task["pressure"],
            effort=recurring_task["effort"],
            status="not started",
            due_date=recurring_task["next_due_date"],
            date_completed=None,
            assigned=0
        )

        current_due_date = datetime.strptime(recurring_task["next_due_date"], "%Y-%m-%d").date()

        if recurring_task["frequency"] == "daily":
            new_due_date = current_due_date + timedelta(days=1)
        elif recurring_task["frequency"] == "weekly":
            new_due_date = current_due_date + timedelta(days=7)
        else:
            continue

        db.update_recurring_task_generation_db(
            recurring_task_id=recurring_task["id"],
            last_generated=target_date,
            next_due_date=new_due_date.strftime("%Y-%m-%d")
        )

        generated_count += 1

    return generated_count