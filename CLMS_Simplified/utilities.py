import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent


def load_data(filename, default):
    path = DATA_DIR / filename
    if not path.exists():
        save_data(filename, default)
        return default
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        print(f"Could not read {filename}; using default data.")
        return default


def save_data(filename, data):
    with (DATA_DIR / filename).open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def ask_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def ask_number(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number of at least {minimum}.")


def pause():
    input("\nPress Enter to continue...")
