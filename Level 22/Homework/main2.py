# მომხმარებელს შემოატანინეთ რიცხვი შემდეგ კი ერთიდან ამ რიცხვამდე დაბეჭდეთ რიცხვების საშუალო არითმეტიკული

num = int(input("Enter a number: "))

total = 0

for i in range(1, num + 1):
    total += i
    average = total / num
    print("Average:", average)
    