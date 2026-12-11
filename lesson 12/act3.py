def add(a,b):
   return a+b

def sub(a,b):
    return a-b

def multiply(a,b):
    return a*b

def div(a,b):
    return a/b

print("Welcome to the calculator")
print("Please select an operation... \na.) addition\nb.) subtraction\nc.) multiplication\nd.) division ")

z=input("Enter your choice: ").lower()

n1= int(input("Enter the first number: "))
n2= int(input("Enter the second number: "))

if z=="a":
    print(n1, "+", n2, "=", add(n1, n2))
elif z=="b":
    print(n1, "-", n2, "=", sub(n1, n2))
elif z=="c":
    print(n1, "*", n2, "=", multiply(n1,n2))
elif z=="d":
    print(n1, "/", n2, "=", div(n1,n2))
else:
    print("Invalid.")

