try:
    a={"Name":"Siva"}
    print(a["Age"])
except KeyError:
    print("Key not found in dictionary.")