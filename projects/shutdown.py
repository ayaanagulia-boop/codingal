sd=str(input("Do you want the system to shut down?(Yes/No): "))

def shutdown(s):
    if sd=="yes":
        print("\nSHUTTING DOWN!")
    elif sd=="no":
        print("\nSHUT DOWN ABORT!")
    else:
        print("\nINVALID RESPONSE, PLEASE USE INSTRUCTIONS CAREFULLY...")

shutdown(sd)