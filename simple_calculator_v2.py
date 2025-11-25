# Simple Calculator V2

def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract two numbers"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y 

def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y

def power(x, y):
    """Raise x to the power of y"""
    return x ** y

def get_operation_choice():
    """Get the operation choice from the user"""
    print("\nSelect operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Exit")
    
    while True:
        choice = input("\nEnter choice (1/2/3/4/5/6): ")
        if choice in ['1', '2', '3', '4', '5', '6']:
            return choice
        print("Invalid input. Please enter 1, 2, 3, 4, 5, or 6.")

def get_number_input(prompt):
    """Get a number from the user with error handling"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    """Main calculator function"""
    print("Simple Calculator V2")
    print("Perform basic arithmetic operations with improved user experience.")
    
    while True:
        choice = get_operation_choice()

        match choice:
            case '6':
                print("Thank you for using Simple Calculator V2!")
                break
            case '1' | '2' | '3' | '4' | '5':
                num1 = get_number_input("Enter first number: ")
                num2 = get_number_input("Enter second number: ")

                try:
                    match choice:
                        case '1':
                            result = add(num1, num2)
                            print(f"\n{num1} + {num2} = {result}")
                        case '2':
                            result = subtract(num1, num2)
                            print(f"\n{num1} - {num2} = {result}")
                        case '3':
                            result = multiply(num1, num2)
                            print(f"\n{num1} * {num2} = {result}")
                        case '4':
                            result = divide(num1, num2)
                            print(f"\n{num1} / {num2} = {result}")
                        case '5':
                            result = power(num1, num2)
                            print(f"\n{num1} ^ {num2} = {result}")
                except ValueError as e:
                    print(f"\nError: {e}")
            case _:
                print("Invalid choice. Please select a valid operation.")

if __name__ == "__main__":
    main()