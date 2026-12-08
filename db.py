import sqlite3

DB_FILE = "gremlin.db"

def get_connection():
    return sqlite3.connect(DB_FILE)

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date_added TEXT NOT NULL,
                text TEXT NOT NULL,
                pressure TEXT NOT NULL,
                effort TEXT NOT NULL,
                status TEXT NOT NULL,
                due_date TEXT,
                date_completed TEXT,
                assigned INTEGER NOT NULL DEFAULT 0
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS recurring_tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                pressure TEXT NOT NULL,
                effort TEXT NOT NULL,
                frequency TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'active',
                last_generated TEXT,
                next_due_date TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                alert_date TEXT NOT NULL,
                text TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'active'
                    CHECK (status IN ('active', 'inactive'))
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS profile (
                id INTEGER PRIMARY KEY,
                name TEXT,
                birthday TEXT,
                preferred_tone TEXT,
                dietary_notes TEXT,
                meal_style TEXT,
                default_day_boundary INTEGER,
                notes TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS memory_context (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                content TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'active',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS meals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                notes TEXT,
                created_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS meal_ingredients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                meal_id INTEGER NOT NULL,
                ingredient TEXT NOT NULL,
                quantity REAL,
                unit TEXT,
                FOREIGN KEY (meal_id) REFERENCES meals (id)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversation_threads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                companion_profile TEXT NOT NULL DEFAULT 'mx_goo',
                status TEXT NOT NULL DEFAULT 'active',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                summary TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                thread_id INTEGER NOT NULL,
                role TEXT NOT NULL
                    CHECK (role IN ('user', 'assistant', 'system', 'note')),
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (thread_id) REFERENCES conversation_threads (id)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversation_tags (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                thread_id INTEGER NOT NULL,
                tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (thread_id) REFERENCES conversation_threads (id)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS message_tags (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                message_id INTEGER NOT NULL,
                tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (message_id) REFERENCES messages (id)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS memory_fragments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                tags TEXT,
                content TEXT NOT NULL,
                source_type TEXT,
                source_id INTEGER,
                importance INTEGER NOT NULL DEFAULT 3,
                status TEXT NOT NULL DEFAULT 'active',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)

# Task-related functions

#Function to add a task to the database, with optional due date and completion date. The assigned field defaults to 0 (not assigned) when a new task is added.
def add_task_db(date_added, text, pressure, effort, status, due_date=None, date_completed=None, assigned=0):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO tasks (date_added, text, pressure, effort, status, due_date, date_completed, assigned)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (date_added, text, pressure, effort, status, due_date, date_completed, assigned))

#Function to add a recurring task to the database, with optional last generated date. The status defaults to "active" when a new recurring task is added.
def add_recurring_task_db(text, pressure, effort, frequency, next_due_date, status="active", last_generated=None):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO recurring_tasks (text, pressure, effort, frequency, status, last_generated, next_due_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (text, pressure, effort, frequency, status, last_generated, next_due_date))

#Function to get all tasks from the database, ordered by ID. The function returns a list of dictionaries, where each dictionary represents a task with its corresponding fields.
def get_all_tasks_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, date_added, text, pressure, effort, status, due_date, date_completed, assigned
            FROM tasks
            ORDER BY id
        """).fetchall()
        return [dict(row) for row in rows]

#Function to get all recurring tasks from the database, ordered by ID. The function returns a list of dictionaries, where each dictionary represents a recurring task with its corresponding fields.   
def get_all_recurring_tasks_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, text, pressure, effort, frequency, status, last_generated, next_due_date
            FROM recurring_tasks
            ORDER BY id
        """).fetchall()
        return [dict(row) for row in rows]

#Function to update the status of a task in the database. If the new status is "completed", the function also updates the date_completed field and sets assigned to 0 (not assigned). If the new status is not "completed", it clears the date_completed field. The function returns True if the update was successful (i.e., at least one row was affected) and False otherwise.    
def update_task_status_db(task_id, new_status, date_completed=None):
    with get_connection() as conn:
        if new_status == "completed":
            cursor = conn.execute("""
                UPDATE tasks
                SET status = ?, date_completed = ?, assigned = 0
                WHERE id = ?
            """, (new_status, date_completed, task_id))
        else:
            cursor = conn.execute("""
                UPDATE tasks
                SET status = ?, date_completed = NULL
                WHERE id = ?
            """, (new_status, task_id))
        return cursor.rowcount > 0

#Function to update the last generated date and next due date of a recurring task in the database. The function takes the recurring task ID, the last generated date, and the next due date as parameters. It returns True if the update was successful (i.e., at least one row was affected) and False otherwise.
def update_recurring_task_generation_db(recurring_task_id, last_generated, next_due_date):
    with get_connection() as conn:
        cursor = conn.execute("""
            UPDATE recurring_tasks
            SET last_generated = ?, next_due_date = ?
            WHERE id = ?
        """, (last_generated, next_due_date, recurring_task_id))
        return cursor.rowcount > 0

#Function to get a task by its ID from the database. The function takes the task ID as a parameter and returns a dictionary representing the task with its corresponding fields if found, or None if no task with the given ID exists in the database.
def get_task_by_id_db(task_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("""
            SELECT id, date_added, text, pressure, effort, status, due_date, date_completed, assigned
            FROM tasks
            WHERE id = ?
        """, (task_id,)).fetchone()
        return dict(row) if row else None

#Function to set the assigned field of all tasks in the database to 0 (not assigned). This function is useful for clearing any existing task assignments before assigning a new task. It does not return any value.
def clear_assigned_tasks_db(conn=None):
    if conn is None:
        with get_connection() as conn:
            conn.execute("""
                UPDATE tasks
                SET assigned = 0
            """)
    else:
        conn.execute("""
            UPDATE tasks
            SET assigned = 0
        """)

#Function to set a specific task as assigned in the database. The function takes the task ID as a parameter, clears any existing task assignments by setting the assigned field of all tasks to 0, and then sets the assigned field of the specified task to 1 (assigned). It returns True if the update was successful (i.e., at least one row was affected) and False otherwise.
def set_assigned_task_db(task_id):
    with get_connection() as conn:
        clear_assigned_tasks_db(conn)
        cursor = conn.execute("""
            UPDATE tasks
            SET assigned = 1
            WHERE id = ?
        """, (task_id,))
        return cursor.rowcount > 0

# Function to get the currently assigned task from the database. The function returns a dictionary representing the assigned task with its corresponding fields if found, or None if no task is currently assigned (i.e., no task has the assigned field set to 1) in the database.
def get_assigned_task_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("""
            SELECT id, date_added, text, pressure, effort, status, due_date, date_completed, assigned
            FROM tasks
            WHERE assigned = 1
            LIMIT 1
        """).fetchone()
        return dict(row) if row else None

#Function to get all non-completed tasks from the database, ordered by ID. The function returns a list of dictionaries, where each dictionary represents a non-completed task with its corresponding fields. This function is useful for retrieving all tasks that are still open and need to be addressed.   
def get_open_tasks_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, date_added, text, pressure, effort, status, due_date, date_completed, assigned
            FROM tasks
            WHERE status != 'completed'
            ORDER BY id
        """).fetchall()
        return [dict(row) for row in rows]

#Function to get all due recurring tasks from the database based on a target date. The function takes a target date as a parameter and returns a list of dictionaries, where each dictionary represents a recurring task that is active and has a next due date that is less than or equal to the target date. The returned tasks are ordered by ID. This function is useful for retrieving all recurring tasks that are due on or before a specific date, allowing for timely generation of new tasks based on the recurring task definitions.
def get_due_recurring_tasks_db(target_date):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, text, pressure, effort, frequency, status, last_generated, next_due_date
            FROM recurring_tasks
            WHERE status = 'active'
              AND next_due_date <= ?
            ORDER BY id
        """, (target_date,)).fetchall()
        return [dict(row) for row in rows]

#Function to get all completed tasks from the database based on a target date. The function takes a target date as a parameter and returns a list of dictionaries, where each dictionary represents a task that has a status of "completed" and a date_completed that matches the target date. The returned tasks are ordered by ID. This function is useful for retrieving all tasks that were completed on a specific date, allowing for tracking and analysis of completed tasks over time.    
def get_completed_tasks_db(target_date):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, date_added, text, pressure, effort, status, due_date, date_completed, assigned
            FROM tasks
            WHERE date_completed = ?
            ORDER BY id
        """, (target_date,)).fetchall()
        return [dict(row) for row in rows]

#Function to get the number of completed tasks from the database. The function executes a SQL query that counts the number of rows in the tasks table where the status is "completed". It returns the count as an integer. This function is useful for quickly retrieving the total number of completed tasks without needing to fetch all task details.
def get_completed_tasks_number_db():
    with get_connection() as conn:
        row = conn.execute("""
            SELECT COUNT(*) AS count
            FROM tasks
            WHERE status = 'completed'
        """).fetchone()
        return row[0] if row else 0

#Function to get all completed tasks from the database, ordered by date completed in descending order and then by ID in descending order. The function returns a list of dictionaries, where each dictionary represents a completed task with its corresponding fields. This function is useful for retrieving all completed tasks sorted by their completion date, allowing for easy tracking of recently completed tasks.
def get_all_completed_tasks_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, date_added, text, pressure, effort, status, due_date, date_completed, assigned
            FROM tasks
            WHERE status = 'completed'
            ORDER BY date_completed DESC, id DESC
        """).fetchall()
        return [dict(row) for row in rows]
    


#Alert-related functions


#Function to add an alert to the database. The function takes the alert date, text, and an optional status (defaulting to "active") as parameters. It inserts a new row into the alerts table with the provided values. This function is useful for creating new alerts that can be displayed to the user based on specific conditions or events.
def add_alert_db(alert_date, text, status="active"):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO alerts (alert_date, text, status)
            VALUES (?, ?, ?)
        """, (alert_date, text, status))

#Function to get all current alerts from the database, ordered by alert date in ascending order and then by ID in ascending order. The function returns a list of dictionaries, where each dictionary represents a current alert with its corresponding fields. This function is useful for retrieving all currently active alerts sorted by their alert date, allowing for easy tracking of recent alerts that need attention.
def get_today_alerts_db(today):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, alert_date, text, status
            FROM alerts
            WHERE alert_date = ?
                AND status = 'active'
            ORDER BY alert_date ASC, id ASC
        """, (today,)).fetchall()
        return [dict(row) for row in rows]

#Function to get upcoming alerts from the database, ordered by alert date in ascending order and then by ID in ascending order. The function takes the current date as a parameter and returns a list of dictionaries, where each dictionary represents an upcoming alert with its corresponding fields. This function is useful for retrieving all active alerts that are scheduled for future dates, allowing for proactive management of upcoming alerts.    
def get_upcoming_alerts_db(today, conn=None):
    if conn is None:
        with get_connection() as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("""
                SELECT id, alert_date, text, status
                FROM alerts
                WHERE alert_date > ?
                    AND status = 'active'
                ORDER BY alert_date ASC, id ASC
            """, (today,)).fetchall()
            return [dict(row) for row in rows]
    else:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, alert_date, text, status
            FROM alerts
            WHERE alert_date > ?
                AND status = 'active'
            ORDER BY alert_date ASC, id ASC
        """, (today,)).fetchall()
        return [dict(row) for row in rows]

#Function to get all alerts with the 'active' status from the database, ordered by alert date in ascending order and then by ID in ascending order. The function returns a list of dictionaries, where each dictionary represents an active alert with its corresponding fields. This function is useful for retrieving all alerts that are currently active, regardless of their alert date, allowing for comprehensive tracking of all active alerts in the system.    
def get_all_active_alerts_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, alert_date, text, status
            FROM alerts
            WHERE status = 'active'
            ORDER BY alert_date ASC, id ASC
        """).fetchall()
        return [dict(row) for row in rows]
    
#Function to get all past alerts from the database, ordered by alert date in descending order and then by ID in descending order. The function returns a list of dictionaries, where each dictionary represents a past alert with its corresponding fields. This function is useful for retrieving all alerts that have occurred before the current date, allowing for review and analysis of past alerts.
def get_past_alerts_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, alert_date, text, status
            FROM alerts
            WHERE status != 'active'
            ORDER BY alert_date DESC, id DESC
        """).fetchall()
        return [dict(row) for row in rows]

#Function to get all alerts past the current date from the database that are still active, ordered by alert date in descending order and then by ID in descending order. The function returns a list of dictionaries, where each dictionary represents an expired alert with its corresponding fields. This function is useful for retrieving all alerts that have occurred before the current date but are still marked as active, allowing for identification of alerts that may need to be updated or dismissed.
def get_expired_alerts_db(today, conn=None):
    if conn is None:
        with get_connection() as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("""
                SELECT id, alert_date, text, status
                FROM alerts
                WHERE alert_date < ? AND status = 'active'
                ORDER BY alert_date DESC, id DESC
            """, (today,)).fetchall()
            return [dict(row) for row in rows]
    else:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, alert_date, text, status
            FROM alerts
            WHERE alert_date < ? AND status = 'active'
            ORDER BY alert_date DESC, id DESC
        """, (today,)).fetchall()
        return [dict(row) for row in rows]

#Function to get all alerts from the database, ordered by alert date in descending order and then by ID in descending order. The function returns a list of dictionaries, where each dictionary represents an alert with its corresponding fields. This function is useful for retrieving all alerts regardless of their date or status, allowing for comprehensive review and analysis of all alerts in the system.
def get_all_alerts_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, alert_date, text, status
            FROM alerts
            ORDER BY id DESC
        """).fetchall()
        return [dict(row) for row in rows]
    
#Function to update the status of an alert in the database. The function takes the alert ID and the new status as parameters. It updates the status of the specified alert in the alerts table. The function returns True if the update was successful (i.e., at least one row was affected) and False otherwise. This function is useful for changing the status of an alert, such as marking it as "inactive" or "dismissed" when it is no longer relevant or has been addressed.
def update_alert_status_db(alert_id, new_status):
    with get_connection() as conn:
        cursor = conn.execute("""
            UPDATE alerts
            SET status = ?
            WHERE id = ?
        """, (new_status, alert_id))
        return cursor.rowcount > 0
    


#Profile-related functions




def get_profile_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("""
            SELECT id, name, birthday, preferred_tone, dietary_notes, meal_style, default_day_boundary, notes
            FROM profile
            WHERE id = 1
        """).fetchone()
        return dict(row) if row else None
    
def upsert_profile_db(name, birthday, preferred_tone, dietary_notes, meal_style, default_day_boundary, notes):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("""
            SELECT id
            FROM profile
            WHERE id = 1
        """).fetchone()

        if row:
            cursor = conn.execute("""
                UPDATE profile
                SET name = ?, birthday = ?, preferred_tone = ?, dietary_notes = ?, meal_style = ?, default_day_boundary = ?, notes = ?
                WHERE id = 1
            """, (name, birthday, preferred_tone, dietary_notes, meal_style, default_day_boundary, notes))
        else:
            cursor = conn.execute("""
                INSERT INTO profile (id, name, birthday, preferred_tone, dietary_notes, meal_style, default_day_boundary, notes)
                VALUES (1, ?, ?, ?, ?, ?, ?, ?)
            """, (name, birthday, preferred_tone, dietary_notes, meal_style, default_day_boundary, notes))

        return cursor.rowcount > 0
    



    #Memory context-related functions

def add_memory_context_db(category, content, created_at, updated_at, status="active"):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO memory_context (category, content, status, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?)
        """, (category, content, status, created_at, updated_at))

def get_active_memory_context_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, category, content, status, created_at, updated_at
            FROM memory_context
            WHERE status = 'active'
            ORDER BY updated_at DESC, id DESC
        """).fetchall()
        return [dict(row) for row in rows]
    
def get_memory_context_by_category_db(category):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, category, content, status, created_at, updated_at
            FROM memory_context
            WHERE category = ? AND status = 'active'
            ORDER BY updated_at DESC, id DESC
        """, (category,)).fetchall()
        return [dict(row) for row in rows]
    
def update_memory_context_db(memory_id, new_content, updated_at):
    with get_connection() as conn:
        cursor = conn.execute("""
            UPDATE memory_context
            SET content = ?, updated_at = ?
            WHERE id = ?
        """, (new_content, updated_at, memory_id))
        return cursor.rowcount > 0
        
def get_all_memory_context_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, category, content, status, created_at, updated_at
            FROM memory_context
            ORDER BY updated_at DESC, id DESC
        """).fetchall()
        return [dict(row) for row in rows]
    


#Meal-related functions



def add_meal_db(name, notes, created_at):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO meals (name, notes, created_at)
            VALUES (?, ?, ?)
        """, (name, notes, created_at))

def get_all_meals_db():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, name, notes, created_at
            FROM meals
            ORDER BY id DESC
        """).fetchall()
        return [dict(row) for row in rows]      
    
def get_meal_by_id_db(meal_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("""
            SELECT id, name, notes, created_at
            FROM meals
            WHERE id = ?
        """, (meal_id,)).fetchone()
        return dict(row) if row else None
    


    #Meal ingredient-related functions


def add_meal_ingredient_db(meal_id, ingredient, quantity=None, unit=None):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO meal_ingredients (meal_id, ingredient, quantity, unit)
            VALUES (?, ?, ?, ?)
        """, (meal_id, ingredient, quantity, unit))

def get_meal_ingredients_db(meal_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, meal_id, ingredient, quantity, unit
            FROM meal_ingredients
            WHERE meal_id = ?
            ORDER BY id ASC
        """, (meal_id,)).fetchall()
        return [dict(row) for row in rows]
    
def delete_meal_ingredient_db(ingredient_id):
    with get_connection() as conn:
        cursor = conn.execute("""
            DELETE FROM meal_ingredients
            WHERE id = ?
        """, (ingredient_id,))
        return cursor.rowcount > 0



# Conversation-related functions



def create_conversation_thread_db(title, companion_profile, created_at, updated_at, status="active", summary=None):
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO conversation_threads
                (title, companion_profile, status, created_at, updated_at, summary)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (title, companion_profile, status, created_at, updated_at, summary))
        return cursor.lastrowid


def get_conversation_thread_db(thread_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("""
            SELECT id, title, companion_profile, status, created_at, updated_at, summary
            FROM conversation_threads
            WHERE id = ?
        """, (thread_id,)).fetchone()
        return dict(row) if row else None


def get_all_conversation_threads_db(status=None):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        if status:
            rows = conn.execute("""
                SELECT id, title, companion_profile, status, created_at, updated_at, summary
                FROM conversation_threads
                WHERE status = ?
                ORDER BY updated_at DESC, id DESC
            """, (status,)).fetchall()
        else:
            rows = conn.execute("""
                SELECT id, title, companion_profile, status, created_at, updated_at, summary
                FROM conversation_threads
                ORDER BY updated_at DESC, id DESC
            """).fetchall()

        return [dict(row) for row in rows]


def update_conversation_thread_db(thread_id, title=None, status=None, summary=None, updated_at=None):
    current = get_conversation_thread_db(thread_id)
    if not current:
        return False

    new_title = title if title is not None else current["title"]
    new_status = status if status is not None else current["status"]
    new_summary = summary if summary is not None else current["summary"]
    new_updated_at = updated_at if updated_at is not None else current["updated_at"]

    with get_connection() as conn:
        cursor = conn.execute("""
            UPDATE conversation_threads
            SET title = ?, status = ?, summary = ?, updated_at = ?
            WHERE id = ?
        """, (new_title, new_status, new_summary, new_updated_at, thread_id))
        return cursor.rowcount > 0


def add_message_db(thread_id, role, content, created_at):
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO messages (thread_id, role, content, created_at)
            VALUES (?, ?, ?, ?)
        """, (thread_id, role, content, created_at))

        conn.execute("""
            UPDATE conversation_threads
            SET updated_at = ?
            WHERE id = ?
        """, (created_at, thread_id))

        return cursor.lastrowid


def get_messages_for_thread_db(thread_id, limit=20):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, thread_id, role, content, created_at
            FROM messages
            WHERE thread_id = ?
            ORDER BY id DESC
            LIMIT ?
        """, (thread_id, limit)).fetchall()

        messages = [dict(row) for row in rows]
        messages.reverse()
        return messages


def add_conversation_tag_db(thread_id, tag, created_at):
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO conversation_tags (thread_id, tag, created_at)
            VALUES (?, ?, ?)
        """, (thread_id, tag, created_at))
        return cursor.lastrowid


def get_tags_for_thread_db(thread_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, thread_id, tag, created_at
            FROM conversation_tags
            WHERE thread_id = ?
            ORDER BY tag ASC
        """, (thread_id,)).fetchall()
        return [dict(row) for row in rows]


def get_threads_by_tag_db(tag):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT ct.id, ct.title, ct.companion_profile, ct.status, ct.created_at, ct.updated_at, ct.summary
            FROM conversation_threads ct
            JOIN conversation_tags tags ON ct.id = tags.thread_id
            WHERE tags.tag = ?
            ORDER BY ct.updated_at DESC, ct.id DESC
        """, (tag,)).fetchall()
        return [dict(row) for row in rows]