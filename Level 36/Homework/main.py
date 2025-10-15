def ask_name():
    name = input("What is your name? ")
    print(f"Hello, {name}!")
ask_name()

def ask_2_numbers():
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    total = num1 + num2
    print(f"The sum of {num1} and {num2} is {total}.")
ask_2_numbers()

def multiply_and_divide():
    a = float(input("Enter the first number (a): "))
    b = float(input("Enter the second number (b): "))
    product = a * b
    if b != 0:
        quotient = a / b
        print(f"The product of {a} and {b} is {product}.")
        print(f"The quotient of {a} divided by {b} is {quotient}.")
    else:
        print(f"The product of {a} and {b} is {product}.")
        print("Division by zero is not allowed.")
multiply_and_divide()

def check_if_even_or_odd():
    try:
        num = int(input("Enter a number: "))
        if num % 2 == 0:
            print(f"{num} is an even number.")
        else:
            print(f"{num} is an odd number.")
    except ValueError:
        print("Please enter a valid integer.")
check_if_even_or_odd()

def check_if_positive_or_negative():
    try:
        num = float(input("Enter a number: "))
        if num > 0:
            print(f"{num} is a positive number.")
        elif num < 0:
            print(f"{num} is a negative number.")
        else:
            print("The number is zero.")
    except ValueError:
        print("Please enter a valid number.")
        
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