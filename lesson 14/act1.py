c=input("Enter a string: ")

for i in range (len(c)):
    if c[i]=="a"or c[i]=="A":
        print("A is present")
        break
else:
    print("No A")
        