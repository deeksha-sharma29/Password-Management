# uses: dictinary, loops, conditional statements, module: random, file handling
# website: password (work)
# random module :- file read/ write, real word 


import random
import string

passwords = {}
try:
    with open("password.txt", "r") as file:
    
        for line in file:
            website, password = line.strip().split(":")
            #  strip - remove white spaces
            #  split - split the string
            passwords[website] = password

except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&"
    password = "".join(random.choice(chars) for _ in range(8))
    return password
        
while True:
    print("\n-------PERSONAL PASSWORD GENERATOR-------")
    print("1. Generate Password")
    print("2. View Passwords")
    print("2. Save Passwords")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        site = input("Enter website name: ")
        pwd = input("Enter password: ")

        passwords[site] = pwd

        with open("password.txt", "a") as file:
            file.write(site + ":" + pwd + "\n")
        
        print("Password saved successfully!")

    elif choice == "2":
        if not passwords:
            print("No passwords found.")
        else:
            for site, pwd in passwords.items():
                print(site, ":", pwd)

    elif choice == "3":
        print("Generate password", generate_password())

    elif choice == "4":
        print("Exit")
        break
    else:
        print("Invalid choice. Please try again.")

       

