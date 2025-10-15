num1 = int(input("Enter a number for task 1: "))
total_sum1 = 0
for i in range(1, num1 + 1):
    total_sum1 += i
print(f"The sum of numbers from 1 to {num1} is: {total_sum1}")


# 0000000000000-------------------------000000000000000000000000000
num2 = int(input("Enter a number for task 2: "))
even_sum2 = 0
for i in range(1, num2 + 1):
    if i % 2 == 0:
        even_sum2 += i
print(f"The sum of even numbers from 1 to {num2} is: {even_sum2}")

# 0000000000000-------------------------000000000000000000000000000

num3 = int(input("Enter a number for task 3: "))
even_sum3 = 0
odd_sum3 = 0
for i in range(1, num3 + 1):
    if i % 2 == 0:
        even_sum3 += i
    else:
        odd_sum3 += i
print(f"The sum of even numbers from 1 to {num3} is: {even_sum3}")
print(f"The sum of odd numbers from 1 to {num3} is: {odd_sum3}")

# 0000000000000-------------------------000000000000000000000000000

num4 = int(input("Enter a number for task 4: "))
multiple_of_5_sum = 0
multiple_of_3_sum = 0

i = 1
while i <= num4:
    if i % 5 == 0:
        multiple_of_5_sum += i
    if i % 3 == 0:
        multiple_of_3_sum += i
    i += 1

print(f"The sum of multiples of 5 from 1 to {num4} is: {multiple_of_5_sum}")
print(f"The sum of multiples of 3 from 1 to {num4} is: {multiple_of_3_sum}")