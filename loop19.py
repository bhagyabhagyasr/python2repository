# Find the product of numbers from 1 to n


n=int(input("Enter limit"))

p=1
i=1
while i<n:
	p=p*i
	i=i+1
print("product",p)