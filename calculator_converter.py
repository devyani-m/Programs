

# Fixed example rates (1 USD = x). Update these as needed.
CURRENCY_RATES = {"USD": 1.0, "EUR": 0.92, "GBP": 0.79, "INR": 83.0}


# ---------- Input helpers (while loops for validation) ----------

def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("  Invalid number. Please try again.")


def get_choice(prompt, valid_options):
    """Keep asking until the user enters one of the valid options."""
    while True:
        choice = input(prompt).strip().upper()
        if choice in valid_options:
            return choice
        print(f"  Please choose one of: {', '.join(valid_options)}")


# ---------- Calculation functions (each does one job) ----------

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None  # signals an error to the caller
    return a / b


def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles / 0.621371


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def convert_currency(amount, from_cur, to_cur):
    in_usd = amount / CURRENCY_RATES[from_cur]
    return in_usd * CURRENCY_RATES[to_cur]


# ---------- Menu actions ----------

def run_arithmetic():
    print("\n-- Arithmetic --")
    a = get_number("First number: ")
    op = get_choice("Operator (+, -, *, /): ", ["+", "-", "*", "/"])
    b = get_number("Second number: ")

    if op == "+":
        result = add(a, b)
    elif op == "-":
        result = subtract(a, b)
    elif op == "*":
        result = multiply(a, b)
    else:
        result = divide(a, b)

    if result is None:
        print("Error: cannot divide by zero.")
    else:
        print(f"Result: {a} {op} {b} = {result:g}")


def run_unit_conversion():
    print("\n-- Unit Conversion --")
    print("1. Kilometers to miles")
    print("2. Miles to kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    choice = get_choice("Choose (1-4): ", ["1", "2", "3", "4"])
    value = get_number("Enter value: ")

    if choice == "1":
        print(f"{value:g} km = {km_to_miles(value):.2f} miles")
    elif choice == "2":
        print(f"{value:g} miles = {miles_to_km(value):.2f} km")
    elif choice == "3":
        print(f"{value:g} °C = {celsius_to_fahrenheit(value):.2f} °F")
    else:
        print(f"{value:g} °F = {fahrenheit_to_celsius(value):.2f} °C")


def run_currency_conversion():
    print("\n-- Currency Conversion --")
    codes = list(CURRENCY_RATES)
    print("Available:", ", ".join(codes))
    amount = get_number("Amount: ")
    from_cur = get_choice("From currency: ", codes)
    to_cur = get_choice("To currency: ", codes)
    result = convert_currency(amount, from_cur, to_cur)
    print(f"{amount:g} {from_cur} = {result:.2f} {to_cur}")
    print("(Rates are fixed examples, not live.)")


# ---------- Main loop ----------

def main():
    print("=== Calculator & Unit Converter ===")
    while True:
        print("\n1. Arithmetic")
        print("2. Unit conversion")
        print("3. Currency conversion")
        print("4. Quit")
        choice = get_choice("Choose an option (1-4): ", ["1", "2", "3", "4"])

        if choice == "1":
            run_arithmetic()
        elif choice == "2":
            run_unit_conversion()
        elif choice == "3":
            run_currency_conversion()
        else:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
