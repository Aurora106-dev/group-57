# გააკეთეთ სარეგისტრაციო, მომხმარებელს შემოატანიეთ სახელი და პაროლი, რეგისტრაციის შემდეგ მოხმარებელი უნდა შევიდეს ექაუნთზე, შეეკითხეთ სახელი და პაროლი მომხარებელს რათა შევიდეს ექაუნთზე სანამ მომხმარებელი არ შეიტანს იმ ინფორმაციას რაც შეიყვანა რეგისტრაციის დროს მანამ დაიბეჭდოს რომ შეტანილი ინფორმაცია არასწორია და შეეკითხოს თავიდან, ხოლო თუ მომხმარებელმა ყველაფერი სწორად შეიყვანა დაიბეჭდოს welcome

registered_users = {}

def register():
    username = input("Enter your username for registration: ")
    password = input("Enter your password for registration: ")
    registered_users[username] = password
    print("Registration successful!")
    
def login():
    while True:
        username = input("Enter your username to login: ")
        password = input("Enter your password to login: ")
        if username in registered_users and registered_users[username] == password:
            print(f"Welcome, {username}!")
            break
        else:
            print("Incorrect username or password. Please try again.")
            
register()
login()