def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b

print("Select one of the four operators- +, -, *, /")
operation=input("Enter an operator: ")

try:
    n1=float(input("Enter the first number: "))
    n2=float(input("Enter the second number: "))

    if operation=="+":
        print("RESULT: ", add(n1,n2))
    elif operation=="-":
        print("RESULT: ", subtract(n1,n2))
    elif operation=="*":
        print("RESULT: ", multiply(n1,n2))
    elif operation=="/":
        print("RESULT: ", divide(n1,n2))
    else:
        print("INVALID.")

except ValueError:
    print("Invalid input. Please enter a valid input.")
except ZeroDivisionError:
    print("Error! Cannot divide by zero.")
        