try:
    print(10/0)
except ZeroDivisionError:
    print("error occurred")
finally:
    print("Execution completed.") 