import random

random.seed(10)
rn=random.randint(1,10)

for b in range(1,3):
    a=int(input("Enter an integer between 1 and 10: "))
    if a==rn:
        print("Corectly guessed")
        break
    else:
        print("Not a match.")
else:
    print("Out of attempts. The correct answer was", rn)