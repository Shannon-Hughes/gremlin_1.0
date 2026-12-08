from memory import memory_context
import tasks
import alerts


def prompt_yes_no(message):
    while True:
        choice = input(message).strip().lower()
        if choice in ("y", "yes"):
            return True
        elif choice in ("n", "no"):
            return False
        else:
            print("Invalid input. Please enter 'y' or 'n'.")


def prompt_menu_choice(message, options):
    while True:
        choice = input(message).strip()
        if choice in options:
            return choice
        else:
            print(f"Invalid input. Please enter one of the following: {', '.join(options)}")


def prompt_task_id(message="\nEnter the ID of the task you want to update (or 'cancel'): "):
    while True:
        task_id_input = input(message).strip().lower()

        if task_id_input == "cancel":
            return None

        if not task_id_input.isdigit():
            print("\nThat is not a valid task ID.")
            continue

        task_id = int(task_id_input)

        if not tasks.task_id_exists(task_id):
            print("\nThat task ID does not exist.")
            continue

        return task_id


def prompt_alert_id(message="\nEnter the ID of the alert you want to update (or 'cancel'): "):
    while True:
        alert_id_input = input(message).strip().lower()

        if alert_id_input == "cancel":
            return None

        if not alert_id_input.isdigit():
            print("\nThat is not a valid alert ID.")
            continue

        alert_id = int(alert_id_input)

        if not alerts.alert_id_exists(alert_id):
            print("\nThat alert ID does not exist.")
            continue

        return alert_id
    
def prompt_memory_id(message="\nEnter the ID of the memory you want to update (or 'cancel'): "):
    while True:
        memory_id_input = input(message).strip().lower()

        if memory_id_input == "cancel":
            return None

        if not memory_id_input.isdigit():
            print("\nThat is not a valid memory ID.")
            continue

        memory_id = int(memory_id_input)

        if not memory_context.memory_id_exists(memory_id):
            print("\nThat memory ID does not exist.")
            continue

        return memory_id
    

    

def prompt_status_choice(message, valid_statuses, allow_cancel=True):
    while True:
        choice = input(message).strip().lower()

        if allow_cancel and choice == "cancel":
            return None

        if choice in valid_statuses:
            return choice

        print(f"\nInvalid input. Please enter one of: {', '.join(valid_statuses)}" + (" or 'cancel'." if allow_cancel else "."))