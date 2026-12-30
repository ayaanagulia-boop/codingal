print("Target- to ensure if the age entered by the user is correct and if its even or odd ")

try:
    age=int(input("Enter your age: "))

    
    if age<0:
     print("INVALID AGE")
    elif age%2==0:
        print("Your age is even")
    elif age%2==1:
        print("Your age is odd")
    
except ValueError as v:
    print("Value error", v)