# A calculator that performs basic calculations with validation and a simple menu loop.

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def power(base, exponent):
    return base ** exponent

def sqrt(x):
    return x ** 1/2

# This function is used to get a floating-point number input from the user, with error handling to ensure that the input is valid.
def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

#this function is used to get an integer input from the user, with error handling to ensure that the input is valid.
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")

# The main function that displays the menu and handles user input to perform the selected operation.
def main():
    print("Select operation:")
    print("1. add")
    print("2. subtract")
    print("3. multiply")
    print("4. divide")
    print("5. factorial")
    print("6. power")
    print("7. SquareRoot")
    print("8. quit")
# The program runs in a loop, allowing the user to perform multiple calculations 
    while True:
        choice = input("Enter choice (1/2/3/4/5/6/7/8): ").strip()

        if choice == "8":
            print("Goodbye!")
            break

        if choice not in {"1", "2", "3", "4", "5", "6", "7", "8"}:
            print("Invalid choice. Please choose 1-8.")
            continue
        # 
        if choice == "7":
            import math
            user_num = get_int("Enter positive number: ")
            if user_num < 0:
                print("Please enter non negative number")
                continue
            result = math.sqrt(user_num)
            print(f"The Sqaure root of {user_num} is {result}")
            continue


        if choice == "6":
            base = get_int("Enter the base")
            exponent = get_int("Enter the exponent")
            print(f"{base} raised to the power of {exponent} is {power(base,exponent)}")

        if choice == "5":
            n = get_int("Enter a non-negative integer: ")
            if n < 0:
                print("Factorial is only defined for non-negative integers.")
                continue
            print(f"factorial of {n} is {factorial(n)}")
            continue

        number1 = get_float("Enter the first number: ")
        number2 = get_float("Enter the second number: ")

        if choice == "1":
            print(f"{number1} + {number2} = {add(number1, number2)}")
        elif choice == "2":
            print(f"{number1} - {number2} = {subtract(number1, number2)}")
        elif choice == "3":
            print(f"{number1} * {number2} = {multiply(number1, number2)}")
        elif choice == "4":
            if number2 == 0:
                print("Cannot divide by zero.")
            else:
                print(f"{number1} / {number2} = {divide(number1, number2)}")


if __name__ == "__main__":
    main()
