def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b


while True:
    print("\n--- Calculator Menu ---")
    print("Add")
    print("Subtract")
    print("Multiply")
    print("Divide")
    print("Exit")

    choice = input("Choose an operation: ").lower()

    if choice == "exit":
        print("Calculator closed.")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "add":
        print("Result:", add(num1, num2))

    elif choice == "subtract":
        print("Result:", subtract(num1, num2))

    elif choice == "multiply":
        print("Result:", multiply(num1, num2))

    elif choice == "divide":
        print("Result:", divide(num1, num2))

    else:
        print("Invalid choice! Please try again.")
