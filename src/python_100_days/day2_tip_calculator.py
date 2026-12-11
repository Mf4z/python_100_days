print("Welcome to tip calculator \n")
total = float(input("What was the total bill ? $"))
tips = int(input("How much tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))
total_with_tip = total * (1 + tips / 100)
# Alt
# total_with_tip = total + (total * tips / 100)
pay_per_person = total_with_tip / people
# print("Each person should pay : $%.2f" % pay_per_person)
print(f"Each person should pay : ${pay_per_person:.2f}")
