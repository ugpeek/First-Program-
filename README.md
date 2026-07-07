# First-Program-

A beginner-friendly Python command-line app — your first program!

## What it does

- Greets you by name
- Offers a menu of three actions: hear a joke, reverse a word, or add two numbers
- Loops until you choose to quit

## How to run

```bash
python main.py
```

No dependencies needed — it uses only Python's standard library.

## How to extend it

To add a new menu option:

1. Write a new function (e.g., `def my_feature(): ...`)
2. Add a new numbered item inside `show_menu()`
3. Add a matching `elif choice == "5":` branch inside the `while` loop in `run()`
