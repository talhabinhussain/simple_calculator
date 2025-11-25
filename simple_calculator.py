def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def power(x, y):
    return x ** y

def modulus(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x % y

def main():
    """
    A simple, interactive command-line calculator that performs basic arithmetic operations.
    """
    print("Welcome to the Simple Python Calculator!")
    print("You can add, subtract, multiply, divide, find power, and modulus.")

    while True:
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        print("\nSelect operation:")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/")
        print("5. Power (**)")
        print("6. Modulus (%")
        
        choice = input("Enter choice (1/2/3/4/5/6): ")

        operations = {
            '1': add,
            '2': subtract,
            '3': multiply,
            '4': divide,
            '5': power,
            '6': modulus
        }

        operation = operations.get(choice)

        if operation:
            result = operation(num1, num2)
        else:
            print("Invalid operation choice.")
            continue

        print("-" * 20)
        print(f"Result: {result}")
        print("-" * 20)

        next_calculation = input("Do you want to perform another calculation? (yes/no): ").lower().strip()
        if next_calculation != 'yes':
            print("Thank you for using the calculator. Goodbye!")
            break

if __name__ == "__main__":
    main()
