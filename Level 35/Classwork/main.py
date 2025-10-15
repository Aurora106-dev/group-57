def greet():
    print("Hello, World!")
    
greet()

# _----------------------------------------------------------------------------------------------------------_

def ask_name():
    name = input("What is your name? ")
    print(f"Hello, {name}!")
ask_name()

# _----------------------------------------------------------------------------------------------------------_

def add_numbers():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print(f"The sum is: {num1 + num2}")
    except ValueError:
        print("Please enter valid numbers.")
add_numbers()

def reduce_numbers():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print(f"The difference is: {num1 - num2}")
    except ValueError:
        print("Please enter valid numbers.")
reduce_numbers()

# _----------------------------------------------------------------------------------------------------------_

def multiply_numbers():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print(f"The product is: {num1 * num2}")
    except ValueError:
        print("Please enter valid numbers.")
multiply_numbers()

def divide_numbers():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if num2 == 0:
            print("Cannot divide by zero.")
        else:
            print(f"The quotient is: {num1 / num2}")
    except ValueError:
        print("Please enter valid numbers.")
divide_numbers()

# _----------------------------------------------------------------------------------------------------------_

def find_even_odd():
    try:
        num = int(input("Enter a number: "))
        if num % 2 == 0:
            print(f"{num} is even.")
        else:
            print(f"{num} is odd.")
    except ValueError:
        print("Please enter a valid integer.")
find_even_odd()

# _----------------------------------------------------------------------------------------------------------_

def find_positive_negative():
    try:
        num = float(input("Enter a number: "))
        if num > 0:
            print(f"{num} is positive.")
        elif num < 0:
            print(f"{num} is negative.")
        else:
            print("The number is zero.")
    except ValueError:
        print("Please enter a valid number.")
find_positive_negative()


# _----------------------------------------------------------------------------------------------------------_

def check_age_eligibility():
    try:
        age = int(input("Enter your age: "))
        if age >= 18:
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote.")
    except ValueError:
        print("Please enter a valid age.")
check_age_eligibility()

# _----------------------------------------------------------------------------------------------------------_

def number_to_100():
    try:
        num = int(input("Enter a number: "))
        if num < 100:
            print(f"Numbers from {num} to 100:")
            for i in range(num, 101):
                print(i, end=' ')
            print()
        else:
            print("The number is already 100 or greater.")
    except ValueError:
        print("Please enter a valid integer.")
number_to_100()

# _----------------------------------------------------------------------------------------------------------_

def even_numbers_to_100():
    try:
        num = int(input("Enter a number: "))
        if num < 100:
            print(f"Even numbers from {num} to 100:")
            for i in range(num, 101):
                if i % 2 == 0:
                    print(i, end=' ')
            print()
        else:
            print("The number is already 100 or greater.")
    except ValueError:
        print("Please enter a valid integer.")
even_numbers_to_100()

def odd_numbers_to_100():
    try:
        num = int(input("Enter a number: "))
        if num < 100:
            print(f"Odd numbers from {num} to 100:")
            for i in range(num, 101):
                if i % 2 != 0:
                    print(i, end=' ')
            print()
        else:
            print("The number is already 100 or greater.")
    except ValueError:
        print("Please enter a valid integer.")
odd_numbers_to_100()
# _----------------------------------------------------------------------------------------------------------_

def sum_of_numbers():
    try:
        n = int(input("Enter a positive integer: "))
        if n > 0:
            total = sum(range(1, n + 1))
            print(f"The sum of numbers from 1 to {n} is: {total}")
        else:
            print("Please enter a positive integer.")
    except ValueError:
        print("Please enter a valid integer.")
sum_of_numbers()