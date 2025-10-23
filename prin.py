principal_amount=int(input("Enter principal amount ="))
number_years=20
if principal_amount>150000:
	rate_interest=15
	print("a")
else:
	rate_interest=20
simple_interest=principal_amount*number_years*rate_interest/100

print(simple_interest)
