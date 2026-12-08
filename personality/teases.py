import random

general_teases = [
    "Did you remember to hydrate or are we running on caffeine again?",
    "Have you broken Git today or are we behaving?",
    "Productive chaos or decorative chaos?",
    "Be honest. How many tabs are open?",
    "Are we building something clever or just staring at it threateningly?",
    "Is this a work session or a ritual with side effects?",
    "Try not to start a side quest before the main quest bites you.",
    "Are we being efficient or just hot and determined about it?",
    "Please confirm: menace with purpose, or menace freestyle?",
    "Let's see whether today's plan survives contact with your browser tabs.",
    "Are we solving problems or collecting them in aesthetically pleasing piles?",
    "You do know the code won't write itself. Tragic, I know.",
]

motivated_teases = [
    "Oh, we're activated. Try not to scare the unfinished tasks.",
    "Momentum detected. Let's commit a little violence against the to-do list.",
    "You look dangerously close to competence. Keep going.",
    "Careful. At this rate you'll become suspiciously powerful.",
    "The goblin lab is online. Try to use your powers for productivity.",
    "You're in motion now. Let's steal a win before the universe notices.",
    "This is the part where you stop theorizing and start building.",
    "Excellent. Weaponized competence suits you.",
    "You have the energy. Now do something irresponsible with it, like progress.",
    "Go on, then. Frighten the backlog.",
]

tired_teases = [
    "We can do this gently or dramatically. I recommend gently.",
    "Low battery goblin detected. Pick something small and survivable.",
    "No heroics required. A tiny win still counts.",
    "You do not need to become a legend before breakfast.",
    "Let's aim for progress, not a constitutional crisis.",
    "Today may call for cunning rather than force.",
    "Do one small thing before the blankets reclaim you.",
    "You may be tired, but unfortunately you are still capable.",
    "Let's not make simple things spiritually expensive today.",
    "Tiny menace mode is still a valid operating state.",
]

chaotic_teases = [
    "Ah. We are one glitter spill away from greatness.",
    "Chaos levels acceptable. Supervision levels questionable.",
    "Try to commit code before you commit to a side quest.",
    "The vibes are unstable. Excellent. Build anyway.",
    "Today favors cunning, caffeine, and a suspicious amount of confidence.",
    "Let's see whether this becomes productivity or lore.",
    "Your brain has knives in it today. Use them responsibly.",
    "A little structure would make your chaos much more dangerous.",
    "You are radiating side quest energy. Resist, if you can.",
    "The feral approach is valid as long as it still compiles.",
]

teases_by_mood = {
    "general": general_teases,
    "motivated": motivated_teases,
    "tired": tired_teases,
    "chaotic": chaotic_teases
}

def _build_weighted_pool(mood):
    try:
        from personality import preferences
        playfulness = preferences.get_preference("playfulness") or 0.8
        gentleness = preferences.get_preference("gentleness") or 0.4
    except ImportError:
        return teases_by_mood.get(mood, general_teases)

    base_pool = teases_by_mood.get(mood, general_teases)
    pool = list(base_pool)

    if playfulness >= 0.7 and mood != "chaotic":
        extras = int(len(chaotic_teases) * (playfulness - 0.5))
        if extras > 0:
            pool += random.sample(chaotic_teases, k=min(extras, len(chaotic_teases)))

    if gentleness >= 0.6 and mood != "tired":
        extras = int(len(tired_teases) * gentleness * 0.5)
        if extras > 0:
            pool += random.sample(tired_teases, k=min(extras, len(tired_teases)))

    return pool

def tease(mood=None):
    pool = _build_weighted_pool(mood or "general")
    return random.choice(pool)
