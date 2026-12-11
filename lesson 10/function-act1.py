def find_char(string,target):
    c=0
    for char in string:
        if char==target:
            c=c+1
    return c

s=input(str("Enter a string: "))
t=input(str("Enter a character: "))
r=find_char(s,t)
print("count: ",r)


