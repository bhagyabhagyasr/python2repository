# sum of factors of a number

n=int(input('Enter number'))

i=1
s=0

while i<=n:
	if n%i==0:
		print(i)
		s=s+i
	i=i+1
print(s)
