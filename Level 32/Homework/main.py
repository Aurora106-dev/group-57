# Level 32:
# 1) ჩანაწერს უყურეთ თავიდან 
# 2) გააკეთეთ Reverse List და გამოიყენეთ while loop. შემოაბრუნეთ ყველა რიცხვი ლისტში. ახსნა: [1, 2, 3, 4,  5] => [5, 4, 3, 2, 1]
# 3) გააკეთეთ Filter Even Numbers. მიზანი: გაფილტრეთ ყველრა ლუწი რიცხვი და ჩაამატეთ ახალ სიაში და შემდეგ ეგ სია დაპრინტეთ 
# 4) გააკეთეთ Find Maximum და გამოიყენეთ for loop. მიზანი: სიაში უნდა იპოვოთ მაქსიმუმი ინტეჯერი მაგალითად: [1, 546, 456 ,123] => [546]
# 5) გააკეთეთ Find Minimum და გამოიყენეთ for loop. მიზანი: სიაში უნდა იპოვოთ მინიმალური ინტეჯერი მაგალითად: [1, 546, 456 ,123] => [1]
# 6) გააკეთეთ Filter Odd Numbers. მიზანი: გაფილტრეთ ყველრა კენტი რიცხვი და ჩაამატეთ ახალ სიაში და შემდეგ ეგ სია დაპრინტეთ
# 7) გააკეთეთ Sum Of Even Numbers. მიზანი: შეკრიბეთ ყველა ლუწი რიცხვი და შეინახეთ სიაში შემდეგ ეგ სია დაპრინტეთ 10 ჯერ
# 8) გააკეთეთ Sum Of Odd Numbers. მიზანი: შეკრიბეთ ყველა კენტი რიცხვი და შეინახეთ სიაში შემდეგ ეგ სია დაპრინტეთ 10 ჯერ
# 9)  გააკეთეთ While Loop. ეს loop-ი უნდა გაეშვას 50-ჯერ და ზუსტად 47 loop-ზე უნდა შეჩერდეს loop-ი, თითოეულ loop-ის დატრიალებაზე უნდა დაპრინტოს მერამდენე დატრიალება მოხდა ანუ: Loop 1 Loop 2 Loop 3 და ასე შემდეგ. მინიშნება: შექმენით Counter ცვლადი და მასში შეინახეთ 0 ციფრი ყოველ loop-ის დატრიალებაზე უნდა მოიმატოს ერთით.

# Boss Level: გახსენით მაღაზია სახელად PC Parts, სადაც შეგიძლიათ შეიძინოთ სხვადასხვა კომპიუტერული ნაწილი მაგალითად: პროცესორები, ვიდეო ბარათები, ოპერატიული მეხსიერება, კვების ბლოკები, კორპუსები და სხვა. თითოეულ პროდუქტს მიანიჭეთ შესაბამისი ფასი. საბოლოოდ, დაპრინტეთ ჩეკი, სადაც ჩამოთვლილი იქნება შეძენილი ნივთები და ჯამური თანხა.

# _>-----------------------------------------------------------------------------------------------------------------------------------<_
def reverse_list_while(lst): # 2) გააკეთეთ Reverse List და გამოიყენეთ while loop. შემოაბრუნეთ ყველა რიცხვი ლისტში. ახსნა: [1, 2, 3, 4, 5] => [5, 4, 3, 2, 1]
    reversed_list = []
    i = len(lst) - 1
    while i >= 0:
        reversed_list.append(lst[i])
        i -= 1
    return reversed_list

# _----------------------------------------------------------------------------------------------------------_
def filter_even(lst): # 3) გააკეთეთ Filter Even Numbers. მიზანი: გაფილტრეთ ყველრა ლუწი რიცხვი და ჩაამატეთ ახალ სიაში და შემდეგ ეგ სია დაპრინტეთ
    evens = []
    for x in lst:
        if x % 2 == 0:
            evens.append(x)
    return evens

# _----------------------------------------------------------------------------------------------------------_
def filter_odd(lst): # 6) გააკეთეთ Filter Odd Numbers. მიზანი: გაფილტრეთ ყველრა კენტი რიცხვი და ჩაამატეთ ახალ სიაში და შემდეგ ეგ სია დაპრინტეთ
    odds = []
    for x in lst:
        if x % 2 != 0:
            odds.append(x)
    return odds

# _----------------------------------------------------------------------------------------------------------_
def find_max_for(lst): # 4) გააკეთეთ Find Maximum და გამოიყენეთ for loop. მიზანი: სიაში უნდა იპოვოთ მაქსიმუმი ინტეჯერი მაგალითად: [1, 546, 456 ,123] => [546]
    if not lst:
        return None
    maximum = lst[0]
    for x in lst:
        if x > maximum:
            maximum = x
    return maximum

# _----------------------------------------------------------------------------------------------------------_
def find_min_for(lst): # 5) გააკეთეთ Find Minimum და გამოიყენეთ for loop. მიზანი: სიაში უნდა იპოვოთ მინიმალური ინტეჯერი მაგალითად: [1, 546, 456 ,123] => [1]
    if not lst:
        return None
    minimum = lst[0]
    for x in lst:
        if x < minimum:
            minimum = x
    return minimum

# _----------------------------------------------------------------------------------------------------------_
def sum_numbers(lst): # Helper function for sum of even/odd numbers
    total = 0
    for x in lst:
        total += x
    return total

# _----------------------------------------------------------------------------------------------------------_
def loop_until_47(): # 9) გააკეთეთ While Loop. ეს loop-ი უნდა გაეშვას 50-ჯერ და ზუსტად 47 loop-ზე უნდა შეჩერდეს loop-ი
    counter = 0
    while counter < 50:
        counter += 1
        print(f"Loop {counter}")
        if counter == 47:
            print("Stopped at loop 47.")
            break

# _----------------------------------------------------------------------------------------------------------_
def pc_parts_shop(): # Boss Level: PC Parts Shop
    catalog = {
        "CPU": 250.0,
        "GPU": 400.0,
        "RAM": 80.0,
        "PSU": 90.0,
        "Case": 70.0,
        "SSD": 120.0
    }

    print("\nWelcome to PC Parts shop. Available products:")
    items = list(catalog.items())
    for idx, (name, price) in enumerate(items, start=1):
        print(f"{idx}. {name} - ${price:.2f}")

    cart = []
    while True:
        choice = input("\nEnter product number to add (or 'done' to finish): ").strip()
        if choice.lower() in ("done", "q", "quit", "exit"):
            break
        if not choice.isdigit():
            print("Please enter a number.")
            continue
        idx = int(choice)
        if idx < 1 or idx > len(items):
            print("Invalid product number.")
            continue
        product_name, product_price = items[idx - 1]
        qty_str = input(f"Enter quantity for {product_name}: ").strip()
        if not qty_str.isdigit() or int(qty_str) <= 0:
            print("Invalid quantity.")
            continue
        qty = int(qty_str)
        cart.append((product_name, product_price, qty))
        print(f"Added {qty} x {product_name} to cart.")

    print("\n--- Receipt ---")
    total = 0.0
    if not cart:
        print("No items purchased.")
    else:
        for name, price, qty in cart:
            line_total = price * qty
            total += line_total
            print(f"{name} x{qty} - ${price:.2f} each -> ${line_total:.2f}")
        print(f"Total: ${total:.2f}")
    print("---------------\n")


if __name__ == "__main__": # ეს კოდის ბლოკი სრულდება მხოლოდ მაშინ, როდესაც სკრიპტი პირდაპირ არის გაშვებული (და არა როგორც მოდული) ის აჩვენებს ზემოთ განსაზღვრული სხვადასხვა ფუნქციის გამოყენებას.

    # list (can be changed)
    numbers = [1, 2, 3, 4, 5, 546, 456, 123, 78, 91]

    print("Original list:", numbers)

    rev = reverse_list_while(numbers)
    print("Reversed list (while):", rev)

    evens = filter_even(numbers)
    print("Even numbers filtered:", evens)

    maximum = find_max_for(numbers)
    print("Maximum (for):", maximum)

    minimum = find_min_for(numbers)
    print("Minimum (for):", minimum)

    odds = filter_odd(numbers)
    print("Odd numbers filtered:", odds)

    sum_even = sum_numbers(evens) # 7) გააკეთეთ Sum Of Even Numbers. მიზანი: შეკრიბეთ ყველა ლუწი რიცხვი და შეინახეთ სიაში შემდეგ ეგ სია დაპრინტეთ 10 ჯერ
    sum_even_list = [sum_even] # Storing the sum in a list as per instruction
    print("Sum of even numbers stored in list:", sum_even_list) 
    for _ in range(10):
        print(sum_even_list)

    sum_odd = sum_numbers(odds) # 8) გააკეთეთ Sum Of Odd Numbers. მიზანი: შეკრიბეთ ყველა კენტი რიცხვი და შეინახეთ სიაში შემდეგ ეგ სია დაპრინტეთ 10 ჯერ
    sum_odd_list = [sum_odd] # Storing the sum in a list as per instruction
    print("Sum of odd numbers stored in list:", sum_odd_list)
    for _ in range(10):
        print(sum_odd_list)

    print("\nStarting while loop (will stop at 47):")
    loop_until_47()
    pc_parts_shop()