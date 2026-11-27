"""Shared input, display and logging utilities."""
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

def banner(title):
    print("\n" + "=" * 68)
    print(title.center(68))
    print("=" * 68)

def read_int(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Enter a value >= {minimum}."); continue
            if maximum is not None and value > maximum:
                print(f"Enter a value <= {maximum}."); continue
            return value
        except ValueError:
            print("Invalid input. Enter a whole number.")

def read_int_list(prompt, expected=None, minimum=0):
    while True:
        try:
            values = [int(x.strip()) for x in input(prompt).split()]
            if not values: raise ValueError
            if expected is not None and len(values) != expected:
                print(f"Enter exactly {expected} integers."); continue
            if any(x < minimum for x in values):
                print(f"All values must be >= {minimum}."); continue
            return values
        except ValueError:
            print("Invalid list. Separate whole numbers with spaces.")

def pause():
    input("\nPress Enter to return to the main menu...")

def append_log(message):
    path = DATA / "activity.log"
    with path.open("a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().isoformat(timespec='seconds')}] {message}\n")

def save_text(filename, content):
    path = DATA / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path
