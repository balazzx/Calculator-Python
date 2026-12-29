
# Project 01: Interactive Calculator and Unit Converter

# Conversion factors
conversion = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to read valid numbers
def read_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Kilometres to miles
def km_to_miles(km):
    return km * conversion["km_to_miles"]


# Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Kilograms to pounds
def kg_to_pounds(kg):
    return kg * conversion["kg_to_pounds"]


# Unit converter menu
def unit_converter():
    while True:
        print("\n----- UNIT CONVERTER -----")
        print("1. KM to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. KG to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose conversion: ").strip()

        if choice == "1":
            km = read_number("Enter kilometres: ")
            print("Miles:", km_to_miles(km))

        elif choice == "2":
            celsius = read_number("Enter Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(celsius))

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", kg_to_pounds(kg))

        elif choice == "4":
            break

        else:
            print("Invalid choice! Please select 1 to 4.")


# Currency converter
def currency_converter():
    print("\n----- CURRENCY CONVERTER -----")
    print("Enter the exchange rate manually.")

    amount = read_number("Enter amount: ")
    rate = read_number("Enter exchange rate: ")

    if rate < 0:
        print("Exchange rate cannot be negative.")
    else:
        result = amount * rate
        print("Converted amount:", result)


# Main calculator menu
def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit and Currency Converter")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", add(a, b))

        elif choice == "2":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", subtract(a, b))

        elif choice == "3":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", multiply(a, b))

        elif choice == "4":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", divide(a, b))

        elif choice == "5":
            while True:
                print("\n----- CONVERSION MENU -----")
                print("1. Unit Converter")
                print("2. Currency Converter")
                print("3. Back to Main Menu")

                sub_choice = input("Choose an option: ").strip()

                if sub_choice == "1":
                    unit_converter()

                elif sub_choice == "2":
                    currency_converter()

                elif sub_choice == "3":
                    break

                else:
                    print("Invalid choice! Please select 1 to 3.")

        elif choice == "6":
            print("Thank you for using the calculator!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# Start the program
if __name__ == "__main__":
    main()
