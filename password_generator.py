import random
letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z',
           'A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','#','$','%','&','*','(',')','+']

print("Welcome to the Password Generator!\n")

n_number = int(input("How many numbers would you like in your password ?\n"))
n_letters = int(input("How many letters would you like in your password ?\n"))
n_symbols = int(input("How many symbols would you like in your password ?\n"))

password = []

for i in range(1,n_number + 1):
    char = random.choice(numbers)
    password += char
for i in range(1,n_letters + 1):
    char = random.choice(letters)
    password += char
for i in range(1,n_symbols + 1):
    char = random.choice(symbols)
    password += char

random.shuffle(password)

final_password = "".join(password)
print(f"Your generated password is: {final_password}")
