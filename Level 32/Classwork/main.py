import random

random_numbers = [random.randint(1, 100) for _ in range(10)]

for number in random_numbers:
    if number % 5 == 0 and number % 3 == 0:
        print(f"{number} არის ხუთის ჯერადი და სამის ჯერადი")
    elif number % 5 == 0:
        print(f"{number} არის ხუთის ჯერადი")
    elif number % 3 == 0:
        print(f"{number} არის სამის ჯერადი")
    else:
        print(number)
