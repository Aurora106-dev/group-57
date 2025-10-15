number = int(input("ჩაწერეთ რიცხვი:"))

for i in range(number):
    if i % 2 == 0:
        print(f"რიცხვი {i} ლუწია")
    else:
        print(f"რიცხვი {i} კენტია")