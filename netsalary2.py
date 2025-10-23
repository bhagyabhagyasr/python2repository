basic_salary=int(input("Enter Basic salary ="))

if basic_salary<15000:
	da=basic_salary*17/100
	hra=basic_salary*15/100
	pf=basic_salary*7/100
	
elif basic_salary>=15001 and basic_salary<25000:
	
	da=basic_salary*9/100
	hra=basic_salary*7/100
	pf=basic_salary*10/100
	
else:
	da=basic_salary*7/100
	hra=basic_salary*5/100
	pf=basic_salary*8/100

net_salary=basic_salary+hra+da-pf

print("Net salary of the employee is",net_salary)

