try:
    correct_pin = 2005
    attempts = 3
    while attempts > 0:
        pin = int(input("Enter your PIN: "))
        if pin == correct_pin:
            print("PIN is correct")
            break
        else:
            attempts -= 1
            if attempts == 0:
                print("Wrong PIN.Attempts left:",attempts)
    
    if attempts == 0:
        raise Exception("Card is blocked")
except ValueError:
    print("Invalid PIN format")
    
except Exception as e:
    print("Error:",e)
             