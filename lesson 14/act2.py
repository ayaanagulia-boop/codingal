print("Pass keyword..")

start=int(input("Enter a starting value: "))
end=int(input("Enter an ending value: "))

for i in range(start, end+1):
    if i%20==0:
        print("twist")
    elif i%15==0:
        pass
    elif i%5==0:
        print("Fizz")
    elif i%3==0:
        print("Buzz")
    else:
        print(i)