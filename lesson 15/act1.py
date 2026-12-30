print("Target- to show what a value error exception is.")

try:
    n=int(input("Enter a whole number: "))
    print("your nunber is", n)

except ValueError as e:
    print("value error:", e)
