import random
import os

adjectives = [
    "Chaotic",
    "Glitter-Fueled",
    "Caffeine-Driven",
    "Spreadsheet-Wielding",
    "Kernel-Questioning",
    "Sleep-Deprived",
    "Bug-Hunting",
    "Deadline-Dodging",
    "Syntax-Hexing",
    "Overclocked",
    "Moonlit",
    "Coffee-Blessed",
    "Hyperfixated",
    "Code-Summoning",
    "Task-Hoarding",
    "Dopamine-Seeking",
    "Feral",
    "Unreasonably Powerful",
    "Questionably Supervised",
    "Midnight-Activated",
    "Entropy-Touched",
    "Patchwork",
    "Loop-Casting",
    "Executive-Dysfunction-Defying",
    "Goblin-Mode",
]

nouns = [
    "Gremlin",
    "Raccoon",
    "Goblin",
    "Architect",
    "Mistress of Computer Sciences",
    "Code Witch",
    "Bug Wrangler",
    "Task Goblin",
    "Chaos Engineer",
    "Spreadsheet Sorceress",
    "Keyboard Duelist",
    "Loop Mage",
    "Productivity Cryptid",
    "Vibe Compiler",
    "Syntax Bandit",
    "Error Tamer",
    "Menu Conjurer",
    "Digital Menace",
    "Caffeine Alchemist",
    "Sleepy Tyrant",
    "Dopamine Necromancer",
    "Patch Note Goblin",
    "Alert Hoarder",
    "Terminal Trickster",
    "Debug Duchess",
]

LAST_FILE = "last_title.txt"


def get_last_title():
    if os.path.exists(LAST_FILE):
        with open(LAST_FILE, "r") as f:
            return f.read().strip()
    return None


def save_last_title(title):
    with open(LAST_FILE, "w") as f:
        f.write(title)


def assign_title():
    last = get_last_title()

    while True:
        new_title = f"{random.choice(adjectives)} {random.choice(nouns)}"
        if new_title != last:
            save_last_title(new_title)
            return new_title