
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

def calculate_log():
    return 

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
    print("8. calculate_log")
    print("9. Square")
    print("10. quit")
# The program runs in a loop, allowing the user to perform multiple calculations 
    while True:
        choice = input("Enter choice (1/2/3/4/5/6/7/8/9/10): ").strip()

        if choice == "10":
            print("Goodbye!")
            break

        if choice not in {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10"}:
            print("Invalid choice. Please choose 1-10.")
            continue
        

        # this calculate the log of a number base on the user choice
        if choice == "8":
            import math
            print("\n choose the log options")
            print("1. natural log In")
            print("2. Base 10")
            print("3. Custom (a,base)")
            try:
                choice = input('Enter Choice ("1", "2", "3")')
                if choice == "1":
                    a =float(input("Pease enter non negative number: "))
            # compute natural base        
                    if a <= 0:
                        print("Error: number must be greater than 0")
                    result = math.log(a)
                    print(f"The ln{a} is {result}")

            # compute log in base 10

                if choice == "2":
                    a =float(input("Pease enter non negative number: "))
                    result = math.log10(a)
                    print(f"The log {a} base 10 is {result}")
            # compute log in user choice of base
                if choice == "3":
                    a =float(input("Pease enter non negative number: "))
                    base = int(input("Enter the base number: "))
                    if a <= 0 or a == 1:
                        print("Error: number must be non negative number and not equal to one")
                    result = math.log(a,base)
                    print(f"The log of {a} to base of {base} is {result}")
            except ValueError:
                print("Enter a valid choice")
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
            base = get_int("Enter the base: ")
            exponent = get_int("Enter the exponent: ")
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
