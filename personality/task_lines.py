import random

recommendation_lines = [
    "Gremlin points a claw at the most tempting victim.",
    "This one. Try not to make it a whole saga.",
    "Here. Start with the one least likely to trigger a spiritual crisis.",
    "Gremlin has chosen violence. Against this task.",
    "This is the part where you stop circling and start chewing.",
    "A suspiciously reasonable choice has been identified.",
    "Try this one before your brain invents a side quest.",
    "This task looks survivable. Be brave for like ten minutes.",
    "Start here, menace.",
    "Gremlin slides this task across the table with intent.",
]

completion_lines = [
    "Gremlin scratches the task off the list with satisfaction.",
    "Done. See? The world did not end.",
    "A tiny victory has been secured.",
    "Task completed. You may now be smug about it.",
    "Gremlin approves of this display of competence.",
    "One less thing lurking in the reeds.",
    "Marked complete. Very sexy of you.",
    "Progress has occurred. Try not to scare it away.",
    "That task has been slain and buried with minimal ceremony.",
    "Excellent. Keep the momentum before it gets ideas.",
]

status_update_lines = [
    "Gremlin updates the task list with a knowing little nod.",
    "Status changed. Reality reluctantly adjusts.",
    "The task has been reclassified. Bureaucracy, but make it goblin.",
    "Gremlin scribbles the update into the ledger.",
    "The record has been altered. History bends.",
    "Status updated. Carry on, menace.",
    "The task has entered a new phase of its suffering.",
    "Gremlin shuffles the paperwork with dramatic importance.",
]

error_lines = [
    "That input was bold, but not useful.",
    "Gremlin stares at you. Try that again, but correctly.",
    "Nope. That is not one of the available realities.",
    "Interesting choice. Unfortunately, invalid.",
    "The goblin booth rejects your offering.",
    "That is, technically, nonsense.",
]

empty_task_lines = [
    "No active tasks found. Either you're caught up or something is lurking off-book.",
    "The list is empty. Suspicious.",
    "Gremlin finds no active victims in the queue.",
    "No active tasks. This feels either impressive or dangerous.",
]


def get_recommendation_line():
    return random.choice(recommendation_lines)

def get_completion_line():
    return random.choice(completion_lines)

def get_status_update_line():
    return random.choice(status_update_lines)

def get_error_line():
    return random.choice(error_lines)

def get_empty_task_line():
    return random.choice(empty_task_lines)
