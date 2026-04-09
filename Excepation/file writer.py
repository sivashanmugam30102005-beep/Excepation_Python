try:
    filename=input("Enter the file name: ")
    data=input("Enter text: ")
    
    if filename == "":
        raise Exception("File name cannot be empty")
    
    file=open(filename,"w")
    file.write(data)
   
    print("File created successfully")
except Exception as e:
    print("Error:",e)
finally:
    try:
        file.close()
        print("File closed successfully")
    except NameError:
        print("File was not opened.")