
password = input("Enter password: ")

upper = False
lower = False
number = False
special = False

for i in range(len(password)):

    if password[i].isupper():
        upper = True

    elif password[i].islower():
        lower = True

    elif password[i].isdigit():
        number = True

    else:
        special = True

if len(password) >= 8 and upper and lower and number and special:
    print("Strong Password")
else:
    print("Weak Password")
