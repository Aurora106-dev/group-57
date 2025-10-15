# შექმენით ლისტი სადაც გექნებათ 1-10 ჩათვლით რიცხვები და დაპრინტეთ მხოლოდ ლუწი რიცხვები

num1 = list(range(1,11))

for i in num1:
    if i % 2 == 0:
        print(i)
# output: 2,4,6,8,10

# შექმენით ლისტი სადაც გექნებათ 1-10 ჩათვლით რიცხვები და დაპრინტეტ მოლოდ კენტი რიცხვები

num2 = list(range(1,11))

for i in num2:
    if i % 2 != 0:
        print(i)
# output: 1,3,5,7,9


# შექმენით ლისტი სადაც გექნებათ 1-10 ჩათვლით რიცხვები, დაპრინტეთ ყველა რიცხვი მაგრამ მიუწერეთ რომელია კენტი და რომელია ლუწი

num3 = list(range(1,11))
for i in num3:
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")
# output: 1 is odd, 2 is even, 3 is odd, 4 is even, 5 is odd, 6 is even, 7 is odd, 8 is even, 9 is odd, 10 is even

num4 = list(range(1,11))
even_numbers = []
odd_numbers = []

for i in num4:
    if i % 2 == 0:
        even_numbers.append(i)
    else:
        odd_numbers.append(i)
print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
# output: Even numbers: [2, 4, 6, 8, 10] 
# output: Odd numbers: [1, 3, 5, 7, 9]

#  მომხმარებელს შემოატანინეთ 5 რიცხვი და დაამატეთ ეს რიცხვები სიაში, ბოლოს გამოიტანეთ ტერმინალში ეს სია 

num5 = []
for i in range(5):
    num5.append(input("Enter a number: "))
print("The list of numbers is:", num5)
# output: Enter a number: 1
# output: Enter a number: 2
# output: Enter a number: 3
# output: Enter a number: 4
# output: Enter a number: 5
# output: The list of numbers is: ['1', '2', '3', '4', '5']

# დაიწყეთ რიცხვების სიით, გამოიყენეთ while loop რომ წაშალოთ ყველა რიცხვი ამ სიიდან და გამოიყენეთ pop რო დაპრინტოთ ეს ყველა ელემენტი სანამ ლისტი არ დაცარიელდება

num6 = list(range(1,11))
while num6:
    print(num6.pop())
# output: 10,9,8,7,6,5,4,3,2,1

# შექმენით shopping სია სადაც მომხმარებელს შეეძლება რამე ნებისმიერი პროუქტის დამატება და წაშლა, როდესაც მორჩებიან შოპინგს დაუპრინტეთ საბოლოოდ რა შეიძინეს 

shopping_list = ["milk", "bread", "eggs","cheese","butter","apple"]
while True:
    action = input("Do you want to add or remove an item? (add/remove/quit): ").lower()
    if action == "add":
        item = input("Enter the item you want to add: ")
        shopping_list.append(item)
        print(f"{item} has been added to the shopping list.")
    elif action == "remove":
        item = input("Enter the item you want to remove: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(f"{item} has been removed from the shopping list.")
        else:
            print(f"{item} is not in the shopping list.")
    elif action == "quit":
        print("Final shopping list:", shopping_list)
        break
    else:
        print("Invalid action. Please try again.")
        
# გამოიყენეთ append და pop რომ დაატრიალოთ ლისტი და დაპრინტეთ შემდეგ

num7 = list(range(1,6))
reversed_list = []

while num7:
    reversed_list.append(num7.pop())
print(reversed_list)
# output: [5, 4, 3, 2, 1]