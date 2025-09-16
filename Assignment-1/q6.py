# 6) Authentication: Ask username, password and compare

print("Set USERNAME & PASSWORD: ")
uname = input("Enter USERNAME: ")
pswd = input("Enter PASSWORD: ")

print("USERNAME & PASSWORD set successfully!")

def login():
   uname1 = input("Enter USERNAME: ")
   pswd1  = input("Enter PASSWORD: ")
   if uname1 == uname and pswd1 == pswd:
      print("Login Successfully !")
   else:
      print("Login Failed !")

choice = input("Do you wanna login ? - Y/N : ").lower()
if choice == "y":
   login() 
elif choice == "n":
   print("Thank You !")