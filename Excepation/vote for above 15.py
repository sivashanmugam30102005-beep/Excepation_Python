age=int(input("Enter your age: "))
if age<15:
    raise Exception("Not eligible for voting")
print("Eligible for voting")
