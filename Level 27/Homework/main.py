#1 შექმენით სია, სადაც გექნებათ რიცხვები 1-იდან 10-ის ჩათვლით. თქვენი დავალებაა რომ ამ სიიდან აირჩიოთ ორი ინდექსი და შეკრიბოთ

for i in range(1, 10):
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    index1 = int(input("Enter the first index (0-9): "))
    index2 = int(input("Enter the second index (0-9): "))
    if 0 <= index1 < len(numbers) and 0 <= index2 < len(numbers):
        result = numbers[index1] + numbers[index2]
        print(f"The sum of numbers at indices {index1} and {index2} is: {result}")
    else:
        print("Invalid indices. Please enter indices between 0 and 9.")
    break

# შექმენით სია, სადაც გექნებათ 1-იდან 20-ის ჩათვლით რიცხვები. თქვენი დავალებაა რომ ამ სიიდან აირჩიოთ ორი ინდექსი და გამოიყენოთ for loop-ი რომ 1 ინდექსიდან 2 ინდექსამდე ჩამოთვალოს ციფრებ

for i in range(1, 20):
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    index1 = int(input("Enter the first index (0-19): "))
    index2 = int(input("Enter the second index (0-19): "))
    if 0 <= index1 < len(numbers) and 0 <= index2 < len(numbers) and index1 < index2:
        print(f"Numbers from index {index1} to {index2}:")
        for i in range(index1, index2 + 1):
            print(numbers[i])
    else:
        print("Invalid indices. Please enter indices between 0 and 19, with the first index less than the second.")
        
# შექმენით სია, სადაც გექნებათ 1-იდან 30-ის ჩათვლით რიცხვები. თქენი დავალებაა რომ ამ სიიდან აირჩიოთ ერთი ინდექსი, მომხმარებელმა კი უნდა შეიყვანოს ის ინდექსი რომელიც თქვენ აირჩიეთ. გამოიყანეთ while loop-ი იმისთვის რომ თუ მომხმარებელმა არ შეიყვანა ის ინდექსი რომელიც თქვენ აირჩიეთ, დაბეჭდოთ მესიჯი "Incorrect, Please try again" და ახლიდან მოსთხოვოს რიცხვის შეყვანა. სხვა შემთხვევაში თუ მომხმარებელმა შეიყვანა ინდექსი რომელიც თქვენ აირჩიეთ,  დაბეჭდეთ "You guessed the number!". სხვა შემთხვევაში თუ მომხმარებლის შეყვანილი რიცხვი არის მეტი 30-ზე, ამოუგდოს მესიჯი "Incorrect, You must enter a number from 1 to 30

while True:
    for i in range(1, 30):
        numbers = list(range(30))
    chosen_index = 15
    while True:
        user_input = int(input("Guess the index (0-29): "))
        if user_input < 0 or user_input >= len(numbers):
            print("Incorrect, You must enter a number from 0 to 29.")
        elif user_input == chosen_index:
            print("You guessed the number!")
            break
        else:
            print("Incorrect, Please try again.")
    break

# გააკეთეთ 2 დავალების მზგავსი რამ, მაგრამ უნდა იყოს ეხლა ორი რიცხვის ნამრავლი

for i in range(1, 10):
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    index1 = int(input("Enter the first index (0-9): "))
    index2 = int(input("Enter the second index (0-9): "))
    if 0 <= index1 < len(numbers) and 0 <= index2 < len(numbers):
        result = numbers[index1] * numbers[index2]
        print(f"The product of numbers at indices {index1} and {index2} is: {result}")
    else:
        print("Invalid indices. Please enter indices between 0 and 9.")
    break