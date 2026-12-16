num=int(input("Enter a number: "))

def cube(num):
    return num*num*num


if num%3==0:
    print("YES its divisible\n", cube(num))
else:
    print("Its not divisible by three")