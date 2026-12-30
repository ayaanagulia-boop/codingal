print("TARGET- Try multiple exceptions and finally statemnets.")

try:
    n1,n2=eval(input("Enter 2 numbers to be divided: "))
    a=n1/n2
    print("answer:", a)
except ValueError:
    print("wrong kind of input")
except SyntaxError as c:
    print("syntax error: ",c)
except ZeroDivisionError as p:
    print("error:", p)
except:
    print("invalid.")
else:
    print("good job, no errors!!!!")

finally:
    print("the program is finshed....")