password=input("Enter your password: ")
if len(str(password))<6:
    raise Exception("Password must be at least 6 characters long")
print("Password is valid")