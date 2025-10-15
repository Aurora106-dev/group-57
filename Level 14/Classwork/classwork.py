# 1) გამოიყენეთ ორივე ლოგიკური ოპერატორი and და or და გააკეთეთ ყველა შესაძლო ვარიანტი ლოგიკური წინადადებების,
# and და or ის გამოყენებით გააკეთეთ სხვადასხვა შედარებები რომ მიიღოთ ბულეან ტიპის მონაცაემები true ან false

# ლოგიკური ოპერატორები გვეხმარება რამდენიმე პირობის ერთად შემოწმებაში.
# and (და) - ეს ოპერატორი აბრუნებს True-ს (სიმართლეს) მხოლოდ მაშინ, თუ ყველა პირობა, რომელსაც ის აკავშირებს, არის True.
# or (ან) - ეს ოპერატორი აბრუნებს True-ს (სიმართლეს) მაშინ, თუ ერთი პირობა მაინც, რომელსაც ის აკავშირებს, არის True.

print("--- ლოგიკური ოპერატორი 'and' ---")

# მაგალითი 1: ორივე პირობა True-ა
print(f"5 მეტია 3-ზე და 10 მეტია 5-ზე: {5 > 3 and 10 > 5}") # True and True -> True

# მაგალითი 2: პირველი True, მეორე False
print(f"5 მეტია 3-ზე და 10 ნაკლებია 5-ზე: {5 > 3 and 10 < 5}") # True and False -> False

# მაგალითი 3: პირველი False, მეორე True
print(f"5 ნაკლებია 3-ზე და 10 მეტია 5-ზე: {5 < 3 and 10 > 5}") # False and True -> False

# მაგალითი 4: ორივე პირობა False-ა
print(f"5 ნაკლებია 3-ზე და 10 ნაკლებია 5-ზე: {5 < 3 and 10 < 5}") # False and False -> False

print("\n--- ლოგიკური ოპერატორი 'or' ---")

# მაგალითი 1: ორივე პირობა True-ა
print(f"5 მეტია 3-ზე ან 10 მეტია 5-ზე: {5 > 3 or 10 > 5}") # True or True -> True

# მაგალითი 2: პირველი True, მეორე False
print(f"5 მეტია 3-ზე ან 10 ნაკლებია 5-ზე: {5 > 3 or 10 < 5}") # True or False -> True

# მაგალითი 3: პირველი False, მეორე True
print(f"5 ნაკლებია 3-ზე ან 10 მეტია 5-ზე: {5 < 3 or 10 > 5}") # False or True -> True

# მაგალითი 4: ორივე პირობა False-ა
print(f"5 ნაკლებია 3-ზე ან 10 ნაკლებია 5-ზე: {5 < 3 or 10 < 5}") # False or False -> False

print("\n--- კომბინირებული მაგალითები ---")

# შევქმნათ ცვლადები, რომ უფრო მარტივად შევამოწმოთ
num_a = 10
num_b = 20
num_c = 30

# მაგალითი 1: (True and True) or False -> True or False -> True
print(f"({num_a} ნაკლებია {num_b}-ზე და {num_b} ნაკლებია {num_c}-ზე) ან ({num_a} მეტია {num_c}-ზე): {(num_a < num_b and num_b < num_c) or (num_a > num_c)}")

# მაგალითი 2: (True or False) and False -> True and False -> False
print(f"({num_a} ნაკლებია {num_b}-ზე ან {num_b} მეტია {num_c}-ზე) და ({num_a} მეტია {num_b}-ზე): {(num_a < num_b or num_b > num_c) and (num_a > num_b)}")

# მაგალითი 3: True and (True or False) -> True and True -> True
print(f"({num_a} ნაკლებია {num_b}-ზე) და ({num_b} ნაკლებია {num_c}-ზე ან {num_a} მეტია {num_c}-ზე): {(num_a < num_b) and (num_b < num_c or num_a > num_c)}")