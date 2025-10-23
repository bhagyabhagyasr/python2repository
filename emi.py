P=int(input('Enter loan amount'))

R=int(input('Enter monthly interest'))

N=int(input('Enter number of months'))

Emi=P*R*(1+R)**N/(1+R)**N-1

print('monthly emi =',Emi)