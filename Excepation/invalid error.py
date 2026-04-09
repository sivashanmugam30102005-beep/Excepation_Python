try:
    a=int(input("Enter a number: "))
    print("You entered:", a)
except ValueError:
    print("Error: Invalid input. Please enter a valid number.")