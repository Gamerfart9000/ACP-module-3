try:
    age=int(input("Enter yr age"))
    if age<0:
        raise ValueError("Age is not valid")
    
    if age%2==0:
        print("Age" ,age, "is even")
    else:
        print("Age" ,age, "is odd")
except ValueError as e:
    print(f"Invalid age {e}")

    
