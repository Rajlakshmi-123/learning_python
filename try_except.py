try :
    number = int(input("enter a number "))
    result = 100 /number
    print(f"result : {result}")
except ValueError :
    print("that's not a valid number ")
except ZeroDivisionError :
    print("division by zero")
