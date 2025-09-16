# 7) Authentication: Ask username, password and compare with encryption

print("Register Yourself: ")

stored_uname = input("Set Username: ")
stored_pswd  = input("Set Password: ")

print("Registered Successfully !")

def encryption(stored_pswd):
    return stored_pswd[::-1]

def login():
   uname1 = input("Enter USERNAME: ")
   pswd1  = input("Enter PASSWORD: ")

   encoded_pswd = encryption(stored_pswd)

   if uname1 == stored_uname and encryption(pswd1) == encoded_pswd:
      print("Login Successfully !")
   else:
      print("Login Failed !")

choice = input("Do you wanna login ? - Y/N : ").lower()
if choice == "y":
   login() 
elif choice == "n":
   print("Thank You !")