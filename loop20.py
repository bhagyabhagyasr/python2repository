# product of digits of number

n=int(input("Enter number"))

p=1
while n>0:
	dig=n%10
	p=p*dig
	n//10
print(p)