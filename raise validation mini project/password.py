password = input("enter the password:")
if len(password)<6:
    raise Exception("invalid password")
print("correct")
