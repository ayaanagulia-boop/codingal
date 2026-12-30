print("TARGET-  If the value is divisible by two, then it will run an infinite loop of the bye.")

try:
        n=int(input("enter a number: "))
        if n%2==0:
           while True:
                  print("bye")
        else:
               print("not divisible")
            
        
except ValueError:
        print("invalid")