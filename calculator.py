"""Interactive Calculator & Unit Converter (CLI)."""

# All conversion factors live here, so they can be changed in one place.
FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}


def read_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, for example 12 or 3.5.")


def add(a, b):
    """Return a + b."""
    return a + b


def subtract(a, b):
    """Return a - b."""
    return a - b


def multiply(a, b):
    """Return a * b."""
    return a * b


def divide(a, b):
    """Return a / b, or a message if b is zero."""
    if b == 0:
        return "Cannot divide by zero."
    return a / b


def km_to_miles(km):
    """Convert kilometres to miles."""
    return km * FACTORS["km_to_miles"]


def kg_to_pounds(kg):
    """Convert kilograms to pounds."""
    return kg * FACTORS["kg_to_pounds"]


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit (needs a formula, not one factor)."""
    return c * 9 / 5 + 32


def arithmetic(choice):
    """Ask for two numbers and run the chosen operation."""
    operations = {"1": add, "2": subtract, "3": multiply, "4": divide}
    a = read_number("First number: ")
    b = read_number("Second number: ")
    print("Result:", operations[choice](a, b))


def convert_units():
    """Show the conversion sub-menu and run the chosen conversion."""
    print("\n a) km to miles   b) Celsius to Fahrenheit   c) kg to pounds")
    kind = input("Choose a conversion: ").strip().lower()
    if kind == "a":
        print("Result:", round(km_to_miles(read_number("Kilometres: ")), 4), "miles")
    elif kind == "b":
        print("Result:", round(celsius_to_fahrenheit(read_number("Celsius: ")), 2), "F")
    elif kind == "c":
        print("Result:", round(kg_to_pounds(read_number("Kilograms: ")), 4), "pounds")
    else:
        print("Please pick a, b or c.")


def main():
    """Run the menu until the user chooses Quit."""
    while True:
        print("\n1) Add  2) Subtract  3) Multiply  4) Divide  5) Convert units  6) Quit")
        choice = input("Choose an option: ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        elif choice in ("1", "2", "3", "4"):
            arithmetic(choice)
        elif choice == "5":
            convert_units()
        else:
            print("Please pick a number from 1 to 6.")


if __name__ == "__main__":
    main()