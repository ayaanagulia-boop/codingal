n = int(input("Enter an odd number: "))

if n % 2 != 0:
    for i in range (1, n+1,2):
        for j in range(0, (n-i)//2):
            print(" ", end="")
        num=1
        for j in range(1,i+1):
           print(num, end="")
           num=num+1
        print("")

#second half
    for i in range(n-1, 0, -1):
        if i % 2 == 0:
            continue

        for j in range((n-i)//2):
            print(" ", end="")

        number = 1
        for j in range(1, i+1):
            print(number, end="")
            number = number + 1
        print()

else:
    print("Enter an odd number.")

      