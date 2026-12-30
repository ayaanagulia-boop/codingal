print("TARGET- calcute the customers amount due")

bill=float(input("Enter the total bill: "))
paid=float(input("Enter the amount already paid: "))

def due(bill,paid):
    return bill-paid

print("Amount due: ",due(bill,paid))

