# First-Program-

A beginner Python project with a command-line app and a desktop GUI app.

## Desktop app (CustomTkinter GUI)

```bash
pip install customtkinter
python app.py
```

Features a name greeting, joke button, word reverser, and number adder — all in a modern dark-mode-aware window.

## Command-line app

A beginner-friendly Python command-line app — your first program!

### What it does

- Greets you by name
- Offers a menu of three actions: hear a joke, reverse a word, or add two numbers
- Loops until you choose to quit

### How to run

```bash
python main.py
```

No dependencies needed — it uses only Python's standard library.

### How to extend it

To add a new menu option:

1. Write a new function (e.g., `def my_feature(): ...`)
2. Add a new numbered item inside `show_menu()`
3. Add a matching `elif choice == "5":` branch inside the `while` loop in `run()`

## Requirements

- Python 3.10+
- `customtkinter` (for `app.py` only — see `requirements.txt`)
