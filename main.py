
"""
Simple Calculator
Created by: Aashir Rind
Role: Python Programmer
"""

def add(number1, number2):
    return number1 + number2


def subtract(number1, number2):
    return number1 - number2


def multiply(number1, number2):
    return number1 * number2


def divide(number1, number2):
    if number2 == 0:
        return None
    return number1 / number2


def calculator():
    print("=" * 55)
    print("       SIMPLE CALCULATOR BY AASHIR RIND")
    print("=" * 55)

    while True:
        print("\nAvailable Operations:")
        print("A. Addition (+)")
        print("S. Subtraction (-)")
        print("M. Multiplication (*)")
        print("D. Division (/)")
        print("Q. Quit")

        operation = input("\nChoose an operation: ").strip().upper()

        if operation == "Q":
            print("\nThank you for using my calculator!")
            print("Program Exited Successfully.")
            break

        elif operation in ("A", "S", "M", "D"):
            try:
                number1 = float(input("Enter first number: "))
                number2 = float(input("Enter second number: "))

                if operation == "A":
                    result = add(number1, number2)
                    symbol = "+"

                elif operation == "S":
                    result = subtract(number1, number2)
                    symbol = "-"

                elif operation == "M":
                    result = multiply(number1, number2)
                    symbol = "*"

                elif operation == "D":
                    result = divide(number1, number2)
                    symbol = "/"

                if result is None:
                    print("\nError: Cannot divide by zero!")
                else:
                    print("\n" + "-" * 35)
                    print(f"Result: {number1:g} {symbol} {number2:g} = {result:g}")
                    print("-" * 35)

            except ValueError:
                print("\nInvalid input! Please enter numeric values.")

        else:
            print("\nInvalid operation! Please choose A, S, M, D or Q.")


if __name__ == "__main__":
    calculator()
