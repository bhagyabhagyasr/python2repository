bs=int(input("Enter Basic Salary :"))

if bs<=10000:
	da=bs*20/100
	hra=bs*25/100
	pf=bs*5/100
	
elif 10000<=bs<15000:
	da=bs*10/100
	hra=bs*15/100
	pf=bs*3/100
	
elif 15000<=bs<20000:
	da=bs*9/100
	hra=bs*14/100
	pf=bs*3.5/100
	
	
elif 20000<=bs<25000:
	da=bs*8/100
	hra=bs*13/100
	pf=bs*4/100
	
else:
	da=bs*7/100
	hra=bs*10/100
	pf=bs*5/100
	print("a")
	
netsalary=bs+hra+da-pf
print(netsalary)




	



