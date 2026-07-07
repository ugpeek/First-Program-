def greet(name):
    print(f"\nHello, {name}! Welcome to your first Python app.")


def show_menu():
    print("\nWhat would you like to do?")
    print("  1. Hear a joke")
    print("  2. Reverse a word")
    print("  3. Add two numbers")
    print("  4. Quit")


def tell_joke():
    print("\nWhy do programmers prefer dark mode?")
    print("Because light attracts bugs!")


def reverse_word():
    word = input("Enter a word to reverse: ")
    print(f"Reversed: {word[::-1]}")


def add_numbers():
    try:
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))
        print(f"Result: {a} + {b} = {a + b}")
    except ValueError:
        print("Please enter valid numbers.")


def run():
    print("=== My First Python App ===")
    name = input("What's your name? ").strip() or "friend"
    greet(name)

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            tell_joke()
        elif choice == "2":
            reverse_word()
        elif choice == "3":
            add_numbers()
        elif choice == "4":
            print(f"\nGoodbye, {name}! Keep coding!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    run()
