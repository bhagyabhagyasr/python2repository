# check whethe the number is prime or not


n=int(input("Enter number"))
i=1
s=0

while i<n:
	if n%i==0:
		s=s+i
	i=i+1
print("sum",s)
if s==n:
	print("The number is Prime")
else:
	print("Not prime number")


# 28,496,8128(prime number)