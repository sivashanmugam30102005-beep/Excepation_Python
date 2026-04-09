try:
    mark = int(input("Enter your mark: "))
    if mark < 0 or mark > 100:
        raise Exception("Invalid mark range")
    
    if mark >= 90:
        print("Grade: A")
    elif mark >= 80:
        print("Grade: B")
    elif mark >= 70:
        print("Grade: C")
    else:
        print("fail")
        
except ValueError:
    print("Invalid input.") 
    
except Exception as e:
    print("Error:",e)
    
