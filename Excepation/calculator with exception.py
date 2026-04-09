try:
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))
    print("Choose an operation:+, -, *, /")
    op=input("Enter the operation: ")
    
    if op=='+':
        print("Result:", a+b)
    elif op=='-':
        print("Result:", a-b)
    elif op=='*':
        print("Result:", a*b)
    elif op=='/':
        print("Result:", a/b)
    else:
        print("Invalid operation.")
        
except ZeroDivisionError:
    print("Cannot divide by zero.")
except ValueError:
    print("Invalid input.")