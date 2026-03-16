"""
A calculator for calculating tips!
"""

# Fetch Inputs
percentage_tip = float(input("Percentage to tip: "))
num_people = int(input("Number of people: "))
amount_bill = float(input("Enter bill amount: "))
print()

# Evaluate Tip
fraction_tip = percentage_tip/100
amount_tip = amount_bill * fraction_tip
amount_tip_per_person = amount_tip/num_people

# Evaluate the Total to be Paid
amount_total = amount_bill + amount_tip

# Display Outputs
print("Tip amount:", "$" + str(round(amount_tip, 2)))
print("Total amount", "$" + str(round(amount_total, 2)))
print()
print("Tip per person:", "$" + str(round(amount_tip_per_person, 2)))
print("Total per person:", "$" + str(round(amount_total/num_people, 2)))