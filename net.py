# find net salary of an employee

bs=int(input("enter basic salary"))

DA=bs*20/100
HRA=bs*25/100
PF=bs*5/100

netsalary=bs+DA+HRA-PF

print("Net salary of  an employee is ",netsalary)