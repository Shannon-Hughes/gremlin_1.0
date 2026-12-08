import random
import alerts
import title_assign
import tasks
import db
import fortune_cookie
import meals
import cli_helpers
import state_summary
import context_builder
import conversations
from memory import profile, memory_context
from datetime import datetime
from personality.teases import tease
from personality.moods import mood_responses
from personality.task_lines import (
    get_completion_line, 
    get_empty_task_line, 
    get_error_line, 
    get_status_update_line,
    get_recommendation_line
)



# Function to determine the appropriate greeting based on the current time of day.
def time_greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 18:
        return "Good afternoon"
    else:
        return "Good evening"

# Function to calculate the age of Gremlin in days based on a fixed birthday and the current date.
def gremlin_age():
    birthday = datetime(2026, 3, 16).date()
    today = datetime.now().date()
    age_days = (today - birthday).days
    return age_days

# Introduction function to greet the user, assign a title, and provide a tease and daily summary.    
def introduction():
    name = profile.get_name_db() or "friend"
    print()
    print(f"{time_greeting()}, {name}.")
    print(f"Gremlin is {gremlin_age()} days old and already unionizing.")
    print(f"Today's title: {title_assign.assign_title()}")
    print(tease())
    daily_summary()

# Function to print the main menu options for the user.
def main_menu():
    print("\nMenu:")
    print("1. Alert Menu")
    print("2. Task Menu")
    print("3. Meal Menu")
    print("4. Enter Mood")
    print("5. Update Profile")
    print("6. Have a Fortune Cookie")
    print("7. Memory Menu")
    print("8. Conversation Menu")
    print("9. Exit")
#    print("9. Test Tease")

#Function to print the alert menu options for the user.
def alert_menu():
    print("\nAlert Menu:")
    print("1. View Today's Alerts")
    print("2. Add Alert")
    print("3. Update Alert Status")
    print("4. View Alert History")
    print("5. Return to Main Menu")

#Function to print the task menu options for the user.
def task_menu():
    print("\nTask Menu:")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task Status")
    print("4. Recommend Task")
    print("5. View Assigned Task")
    print("6. Add Recurring Task")
    print("7. View Recurring Tasks")
    print("8. View Today's Completed Tasks")
    print("9. View All Completed Tasks")
    print("10. Return to Main Menu")

#Function to print the meal menu options for the user.
def meal_menu():
    print("\nMeal Menu:")
    print("1. View Meals")
    print("2. Add Meal")
    print("3. Add Meal Ingredient")
    print("4. Delete Meal Ingredient")
    print("5. View Meal Details")
    print("6. Return to Main Menu")

def memory_menu():
    print("\nMemory Menu:")
    print("1. State Summary")
    print("2. View Memory Context")
    print("3. Add Memory Context")
    print("4. Update Memory Context")
    print("5. View Companion Context")
    print("6. Return to Main Menu")

def conversation_menu():
    print("\nConversation Menu:")
    print("1. Create Conversation Thread")
    print("2. Add Message/Note to Thread")
    print("3. View Thread Messages")
    print("4. Add Tag to Thread")
    print("5. Find Threads by Tag")
    print("6. Return to Main Menu")

def daily_summary():
    print("\nDaily Summary:")
    print(alerts.today_summary_alerts_db())
    print()

# Function to add an alert based on user input, with error handling for incorrect formats.
def add_alert():
    if not cli_helpers.prompt_yes_no("\nWould you like to add an alert? (y/n): "):
        print("\nUnderstood, moving on.")
        return

    while True:
        date_str = input("\nEnter alert date (YYYY-MM-DD): ").strip()
        text = input("Enter alert text: ").strip()

        if not date_str or not text:
            print("Both date and alert text are required. Please try again.")
            continue

        result = alerts.add_alert_db(date_str, text)
        if result:
            print("\nGremlin scribbles it onto the wall calendar.")
            break
        else:
            print("\nInvalid date format. Use YYYY-MM-DD. Please try again.")

def update_alert_status():
    print()
    print(alerts.view_current_alerts_db())

    alert_id = cli_helpers.prompt_alert_id()

    if alert_id is None:
        print("\nUnderstood, moving on.")
        return

    new_status = cli_helpers.prompt_status_choice(
        "\nEnter new status (active/inactive) or 'cancel': ",
        ("active", "inactive")
    )

    if new_status is None:
        print("\nUnderstood, moving on.")
        return

    result = alerts.update_alerts_db(alert_id, new_status)

    if result:
        print(f"\n{get_status_update_line()}")
    else:
        print(f"\n{get_error_line()}")

def view_alert_history():
    print()
    print(alerts.view_past_alerts_db())

# Function to add a task based on user input, with error handling for incorrect formats and missing information.
def add_task():
    if not cli_helpers.prompt_yes_no("\nWould you like to add a task? (y/n): "):
        print("\nUnderstood, moving on.")
        return

    while True:
        date_added = datetime.now().strftime("%Y-%m-%d")
        text = input("Enter task description: ").strip()
        pressure = input("Enter task pressure level (low/medium/high): ").lower().strip()
        effort = input("Enter task effort level (low/medium/high): ").lower().strip()
        task_status = input("Enter task status (not started/in progress/completed): ").lower().strip()
        due_date = input("Enter task due date (YYYY-MM-DD) or press Enter to skip: ").strip()
        
        
        if due_date == "":
            due_date = None

        elif not tasks.is_valid_date(due_date):
            print("\nInvalid date format for due date. Use YYYY-MM-DD. Please try again.")
            continue

        if not text:
            print("Task description is required. Please try again.")
            continue

        if pressure not in ("low", "medium", "high"):
            print("\nInvalid pressure level. Please enter low, medium, or high.")
            continue

        if effort not in ("low", "medium", "high"):
            print("\nInvalid effort level. Please enter low, medium, or high.")
            continue

        if task_status not in ("not started", "in progress", "completed"):
            print("\nInvalid task status. Please enter not started, in progress, or completed.")
            continue

        result = tasks.add_task_db(date_added, text, pressure, effort, task_status, due_date)

        if result:
            print("\nGremlin adds the task to the to-do list.")
            break
        else:
            print(get_error_line())

def add_recurring_task():
    if not cli_helpers.prompt_yes_no("\nWould you like to add a recurring task? (y/n): "):
        print("\nUnderstood, moving on.")
        return


    while True:
        text = input("Enter recurring task description: ").strip()
        pressure = input("Enter task pressure level (low/medium/high): ").lower().strip()
        effort = input("Enter task effort level (low/medium/high): ").lower().strip()
        frequency = input("Enter frequency (daily/weekly): ").lower().strip()
        next_due_date = input("Enter first due date (YYYY-MM-DD): ").strip()

        result = tasks.add_recurring_task(text, pressure, effort, frequency, next_due_date)

        if result:
            print("\nGremlin carves the recurring curse into the stone tablet.")
            return
        else:
            print(f"\n{get_error_line()}")

# Function to update the status of a task based on user input, with error handling for incorrect formats and non-existent task IDs.
def update_task_status():
    print()
    print(tasks.view_tasks_db())

    task_id = cli_helpers.prompt_task_id()

    if task_id is None:
        print("\nUnderstood, moving on.")
        return

    while True:
        new_status = cli_helpers.prompt_status_choice(
            "\nEnter new status (not started/in progress/completed) or 'cancel': ",
            ("not started", "in progress", "completed")
        )

        if new_status is None:
            print("\nUnderstood, moving on.")
            return

        result = tasks.update_task_status_db(task_id, new_status)

        if result:
            if new_status == "completed":
                print(f"\n{get_completion_line()}")
            else:
                print(f"\n{get_status_update_line()}")
            return
        else:
            print(f"\n{get_error_line()}")

# This function recommends a task based on the user's mood, retrieving a task that matches the mood and displaying its details, or showing an appropriate message if no tasks are available for that mood.
def recommend_task(last_mood, exclude_task_ids=None, reuse_mood=False):
    if exclude_task_ids is None:
        exclude_task_ids = set()

    if last_mood and not reuse_mood:
        is_this_your_mood = input(
            f"\nStill riding {last_mood}, or has the goblin shifted? (y/n): "
        ).lower().strip()

        if is_this_your_mood in ("y", "yes"):
            mood = last_mood

        else:
            mood = current_mood()
    
    elif reuse_mood:
        mood = last_mood

    else:
        mood = current_mood()

    task = tasks.recommend_task_db(mood, exclude_task_ids=exclude_task_ids)

    if task is None:
        print(f"\n{get_empty_task_line()}")
        return mood
    
    print(tasks.format_task(task))

    assign_task_input = input("\nWould you like to focus on this task? (y/n): ").lower().strip()

    if assign_task_input in ("y", "yes"):
        if tasks.assign_task_db(task["id"]):
            print(f"\n{get_recommendation_line()}")

        else:
            print(f"\n{get_error_line()}")
        return mood
    
    elif assign_task_input in ("n", "no"):
        options = input("Would you like to see another recommendation? (y/n): ").lower().strip()
        if options in ("y", "yes"):
            new_exclude_task_ids = set(exclude_task_ids)
            new_exclude_task_ids.add(task["id"])
            return recommend_task(mood, exclude_task_ids=new_exclude_task_ids, reuse_mood=True)
        else:
            print("\nUnderstood, moving on.")
            return mood
    
    else:
        print(f"\n{get_error_line()}")
        return mood
    
    return mood

# This function allows the user to view the currently assigned task, if any, and provides an option to update its status or get a new recommendation if no task is currently assigned.
def view_assigned_task(last_mood):
    task = tasks.view_assigned_task_db()

    if task is None:
        print(f"\n{get_empty_task_line()}")
        assign_new_task_input = input("Would you like a task recommendation? (y/n): ").lower().strip()

        if assign_new_task_input in ("y", "yes"):
            return recommend_task(last_mood)

        elif assign_new_task_input in ("n", "no"):
            print("\nUnderstood, moving on.")
            return last_mood
        
        else:
            print(f"\n{get_error_line()}")
            return last_mood
    
    else:
        print("\nCurrently assigned task:")
        print(tasks.format_task(task))
        update_this_task_input = input("\nWould you like to update the status of this task? (y/n): ").lower().strip()
        if update_this_task_input in ("y", "yes"):
            update_task_status()
        elif update_this_task_input in ("n", "no"):
            print("\nUnderstood, moving on.")
        return last_mood
    
def view_recurring_tasks():
    print()
    print(tasks.view_recurring_tasks())
    
def view_completed_tasks_today():
    today = datetime.now().strftime("%Y-%m-%d")
    completed_tasks_output = tasks.view_completed_tasks(today)

    if completed_tasks_output:
        print("\nToday's victories: ")
        print(completed_tasks_output)
    else:
        print("\nNo tasks completed today.")

def view_all_completed_tasks():
    print()
    print(tasks.view_all_completed_tasks_db())

# Function to enter the user's mood and provide a response based on predefined mood responses.
def current_mood():
    mood = input("\nHow are you feeling (motivated / tired / chaotic)? ").lower().strip()

    responses = mood_responses.get(mood, ["Unclear state detected. Proceeding anyway."])

    print(random.choice(responses))
    return mood

def get_fortune_cookie():
    print("\nGremlin cracks open a fortune cookie:")
    print(fortune_cookie.get_random_fortune())

    if not cli_helpers.prompt_yes_no("\nWould you like another fortune? (y/n): "):
        print("The fortune cookie crumbles in Gremlin's hand, and he tosses it aside.")
        return

    get_fortune_cookie()

def update_user_profile():
    print("\nLet's update your profile information. You can leave any field blank to keep the current value.")
    name = input("Name: ").strip() or None
    birthday = input("Birthday (YYYY-MM-DD): ").strip() or None
    preferred_tone = input("Preferred tone (e.g., formal, casual, humorous): ").strip() or None
    dietary_notes = input("Dietary notes (e.g., vegetarian, allergies): ").strip() or None
    meal_style = input("Meal style (e.g., home-cooked, takeout, meal prep): ").strip() or None
    default_day_boundary = input("Default day boundary (0-23, blank to keep current): ").strip() or None
    notes = input("Additional notes: ").strip() or None

    result = profile.update_profile_db(
        name=name,
        birthday=birthday,
        preferred_tone=preferred_tone,
        dietary_notes=dietary_notes,
        meal_style=meal_style,
        default_day_boundary=default_day_boundary,
        notes=notes
    )

    if result:
        print("\nProfile updated successfully.")
    else:
        print(f"\n{get_error_line()}")

def add_meal():
    name = input("\nEnter meal name: ").strip()
    notes = input("Enter meal notes (optional): ").strip()

    if meals.add_meal(name, notes):
        print("\nGremlin adds the meal to the log.")
    else:
        print(f"\n{get_error_line()}")
        
def view_meals():
    print("\nGremlin flips open the cookbook:")
    print(meals.view_meals())

def add_meal_ingredient():
    try:
        meal_id = int(input("\nEnter meal ID: ").strip())
    except ValueError:
        print("\nThat is not a valid ID.")
        return

    ingredient = input("Ingredient: ").strip()
    quantity = input("Quantity (optional): ").strip()
    unit = input("Unit (optional): ").strip()

    quantity = quantity if quantity else None
    unit = unit if unit else None

    if meals.add_meal_ingredient(meal_id, ingredient, quantity, unit):
        print("\nGremlin tosses the ingredient into the pot.")
    else:
        print("\nSomething went wrong. The ingredient resists.")

def view_meal_details():
    try:
        meal_id = int(input("\nEnter meal ID: ").strip())
    except ValueError:
        print("\nThat is not a valid ID.")
        return

    print("\nGremlin inspects the dish:")
    print(meals.view_meal_details(meal_id))

def delete_meal_ingredient():
    try:
        ingredient_id = int(input("\nEnter ingredient ID to delete: ").strip())
    except ValueError:
        print("\nThat is not a valid ID.")
        return

    if meals.delete_meal_ingredient(ingredient_id):
        print("\nGremlin flicks the offending ingredient off the counter.")
    else:
        print(f"\n{get_error_line()}")

def view_state_summary():
    print("\nGremlin shares the current state summary:")
    print(state_summary.get_full_context_block())
    print()

def view_memory_context():
    print("\nGremlin retrieves the recent memory inscriptions:")
    print(memory_context.view_memory_db())

def add_memory_context():
    category = input("\nEnter memory category: ").strip()
    content = input("Enter memory content: ").strip()

    if memory_context.add_memory_db(category, content):
        print("\nGremlin etches the memory into the cave wall.")
    else:
        print(f"\n{get_error_line()}")

def update_memory_context():
    memory_id = cli_helpers.prompt_memory_id()

    if memory_id is None:
        print("\nUnderstood, moving on.")
        return
    
    while True:
        new_content = input("Enter new memory content: ").strip()

        if not new_content:
            print(f"\n{get_error_line()}")
            continue

        if memory_context.update_memory_db(memory_id, new_content):
            print("\nGremlin updates the inscription on the wall.")
            return
    
        print(f"\n{get_error_line()}")


def create_conversation_thread():
    title = input("\nThread title: ").strip() or None
    companion_profile = input("Companion profile (default: mx_goo): ").strip() or "mx_goo"

    try:
        thread_id = conversations.create_thread(title=title, companion_profile=companion_profile)
        print(f"\nGremlin opens a new notebook. Thread ID: {thread_id}")
    except Exception as error:
        print(f"\nCould not create thread: {error}")


def add_conversation_message():
    try:
        thread_id = int(input("\nThread ID: ").strip())
    except ValueError:
        print("\nThat is not a valid thread ID.")
        return

    role = input("Role (user/assistant/system/note): ").strip().lower()
    content = input("Message content: ").strip()

    result = conversations.add_message(thread_id, role, content)

    if result:
        print("\nGremlin scribbles the message into the notebook.")
    else:
        print(f"\n{get_error_line()}")


def view_conversation_thread():
    try:
        thread_id = int(input("\nThread ID: ").strip())
    except ValueError:
        print("\nThat is not a valid thread ID.")
        return

    print()
    print(conversations.view_thread_messages(thread_id))


def add_conversation_tag():
    try:
        thread_id = int(input("\nThread ID: ").strip())
    except ValueError:
        print("\nThat is not a valid thread ID.")
        return

    tag = input("Tag: ").strip()
    result = conversations.add_thread_tag(thread_id, tag)

    if result:
        print("\nGremlin adds an index tab to the notebook.")
    else:
        print(f"\n{get_error_line()}")


def find_conversations_by_tag():
    tag = input("\nTag to search: ").strip()
    threads = conversations.find_threads_by_tag(tag)

    if not threads:
        print("\nNo threads found with that tag.")
        return

    print()
    for thread in threads:
        print(conversations.format_thread(thread))        

#def test_tease():
#    mood = input("\nTest mood (general/motivated/tired/chaotic): ").strip().lower()
#
#    if mood not in ("general", "motivated", "tired", "chaotic"):
#        print("\nInvalid mood.")
#        return
#
#    print("\nGremlin tries a line:")
#    for _ in range(5):
#        print(f"- {tease(mood)}")

# Main function to run the program, display the introduction, and handle user menu choices.
def main():
    db.init_db()
    tasks.generate_due_recurring_tasks()
    last_mood = None
    running = True
    introduction()

    while running:
        main_menu()
        choice = input("\nPlease select an option (1-9): ")
        if choice == "1":
            while True:
                alert_menu()
                alert_choice = input("\nPlease select an option (1-5): ")
                if alert_choice == "1":
                    print(alerts.view_current_alerts_db())
                elif alert_choice == "2":
                    add_alert()
                elif alert_choice == "3":
                    update_alert_status()
                elif alert_choice == "4":
                    view_alert_history()
                elif alert_choice == "5":
                    break
                else:
                    print(f"\n{get_error_line()}")

        elif choice == "2":
            while True:
                task_menu()
                task_choice = input("\nPlease select an option (1-10): ")
                if task_choice == "1":
                    print(tasks.view_tasks_db())
                elif task_choice == "2":
                    add_task()
                elif task_choice == "3":
                    update_task_status()
                elif task_choice == "4":
                    last_mood = recommend_task(last_mood)
                elif task_choice == "5":
                    last_mood = view_assigned_task(last_mood)
                elif task_choice == "6":
                    add_recurring_task()
                elif task_choice == "7":
                    view_recurring_tasks()
                elif task_choice == "8":
                    view_completed_tasks_today()
                elif task_choice == "9":
                    view_all_completed_tasks()
                elif task_choice == "10":
                    break
                else:
                    print(f"\n{get_error_line()}")

        elif choice == "3":
            while True:
                meal_menu()
                meal_choice = input("\nPlease select an option (1-6): ")
                if meal_choice == "1":
                    view_meals()
                elif meal_choice == "2":
                    add_meal()
                elif meal_choice == "3":
                    view_meals()
                    add_meal_ingredient()
                elif meal_choice == "4":
                    view_meals()
                    delete_meal_ingredient()
                elif meal_choice == "5":
                    view_meal_details()
                elif meal_choice == "6":
                    break
                else:
                    print(f"\n{get_error_line()}")

        elif choice == "4":
            last_mood = current_mood()
        elif choice == "5":
            update_user_profile()
        elif choice == "6":
            get_fortune_cookie()
        elif choice == "7":
            while True:
                memory_menu()
                memory_choice = input("\nPlease select an option (1-6): ")
                if memory_choice == "1":
                    view_state_summary()
                elif memory_choice == "2":
                    view_memory_context()
                elif memory_choice == "3":
                    add_memory_context()
                elif memory_choice == "4":
                    update_memory_context()
                elif memory_choice == "5":
                    print("\nGremlin assembles the companion context packet: ")
                    print(context_builder.build_context())
                elif memory_choice == "6":
                    break
                else:
                    print(f"\n{get_error_line()}") 
        elif choice == "8":
            while True:
                conversation_menu()
                conversation_choice = input("\nPlease select an option (1-6): ")

                if conversation_choice == "1":
                    create_conversation_thread()
                elif conversation_choice == "2":
                    add_conversation_message()
                elif conversation_choice == "3":
                    view_conversation_thread()
                elif conversation_choice == "4":
                    add_conversation_tag()
                elif conversation_choice == "5":
                    find_conversations_by_tag()
                elif conversation_choice == "6":
                    break
                else:
                    print(f"\n{get_error_line()}")
        elif choice == "9":
            print("\nGremlin slinks back into the vents.")
            running = False
#        elif choice == "9":
#            test_tease()
        else:
            print(f"\n{get_error_line()}")




if __name__ == "__main__":
    main()
