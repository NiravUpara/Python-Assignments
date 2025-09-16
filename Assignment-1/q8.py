# 8) Authentication: Ask username, password and compare with hashing

import hashlib

print("Register Yourself: ")

stored_uname = input("Set Username: ")
stored_pswd  = input("Set Password: ")

print("Registered Successfully !")

def encryption(password):
    encoded_password = password.encode()
    hash_password = hashlib.sha1(encoded_password).hexdigest()
    return hash_password

encrypted_stored_pswd = encryption(stored_pswd)

def login():
   uname1 = input("Enter USERNAME: ")
   pswd1  = input("Enter PASSWORD: ")

   if uname1 == stored_uname and encryption(pswd1) == encrypted_stored_pswd:
      print("Login Successfully !")
   else:
      print("Login Failed !")


choice = input("Do you wanna login ? - Y/N : ").lower()
if choice == "y":
   login() 
elif choice == "n":
   print("Thank You !")