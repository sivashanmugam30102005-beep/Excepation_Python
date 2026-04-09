age = int(input("Enter your age: "))
if age < 18:
    raise Exception("Not Eligible")
print("Eligible")