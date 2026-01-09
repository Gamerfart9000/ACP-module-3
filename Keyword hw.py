def due(bill, pay):
    if pay >= bill:
        due = 0
        print("Payment is sufficient.")
    else:
        due = bill - pay
        print("Payment is insufficient.")
    return due


bill = float(input("Enter the bill amount: "))
pay = float(input("Enter the payment amount: "))

due_amount = due(bill, pay)

print(f"Customer due amount: {due_amount}")
