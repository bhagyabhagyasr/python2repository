basic_salary=int(input("Enter basic salary :"))

if basic_salary<10000:
	da=basic_salary*20/100
	hra=basic_salary*25/100
	pf=basic_salary*5/100
else:
	da=basic_salary*10/100
	hra=basic_salary*15/100
	pf=basic_salary*3/100
net_salary=basic_salary+hra+da-pf
print("Net salary =",net_salary) 