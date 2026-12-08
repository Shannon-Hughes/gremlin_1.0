import random
from pathlib import Path

DEFAULT_FORTUNES = [
    "You will have a pleasant surprise soon.",
    "Now is the time to try something new.",
    "A friend asks only for your time, not your money.",
    "Your hard work will soon pay off.",
    "Happiness begins with facing life with a smile.",
]


def load_fortunes(path=None):
    try:
        base = Path(__file__).parent
        file_path = Path(path) if path else base / "fortunes.txt"
        if not file_path.exists():
            return DEFAULT_FORTUNES
        with file_path.open("r", encoding="utf-8") as f:
            lines = [ln.strip() for ln in f.readlines()]
        fortunes = [ln for ln in lines if ln]
        return fortunes if fortunes else DEFAULT_FORTUNES
    except Exception:
        return DEFAULT_FORTUNES
    
def get_random_fortune():
    fortunes = load_fortunes()
    return random.choice(fortunes)