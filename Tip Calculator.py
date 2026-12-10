print("Welcome to the Tip Calculator")
Bill = float(input("What was the Bill?$"))
Tip = int(input("How much tip would you like to give 10, 12 or 15?"))
People = int(input("How many people to split the bill?"))
Tip_per_cent = Tip/100
Tip_per_bill = Bill*Tip_per_cent
tip_per_person = Bill+Tip_per_bill
total_bill = tip_per_person/People
final_amount = round(total_bill)
print(f"Each person should pay? {final_amount}")
