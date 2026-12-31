print("welcome to rock papaer scissors")
import random
cs=0
us=0


def game():
 global us, cs
 a=["rock","paper","scissors"]
 cc=random.choice(a)
 uc=input("Please choose either rock ,papaer or scissors: ")

 if uc==cc:
  cs=cs+1
  us=us+1
  print("Its a tie!!!, both ge a point\n", "computer score = ",cs,"User score = ",us)

 elif (uc=="rock" and cc=="paper") or (uc=="paper" and cc=="scissors") or(uc=="scissors" and cc=="rock"):
  cs=cs+1
  print("The computer won...\nThe computer chose",cc,"\ncomputer score = ",cs,"\nUser score = ",us)

 elif (cc=="rock" and uc=="paper") or (cc=="paper" and uc=="scissors") or(cc=="scissors" and uc=="rock"):
  us=us+1
  print("You win!!!\nThe computer chose",cc,"\ncomputer score = ",cs,"\nUser score = ",us )

 else:
  print("INVALID...")

 pa=input("Do you wish to play again??(yes/no): ")
 if pa== "yes":
   print("WISH GRANTED.")
   game()
 else:
   print("Okay....thanks for playing anayways.")



game()

