mark1=int(input("Enter physics mark :"))
mark2=int(input("Enter chemistry mark :"))
mark3=int(input("Enter maths mark :"))
avg=mark1+mark2+mark3/3
print("avarage mark =",avg)

if avg>=100:
	grade="A"
elif avg>=90 and avg>100:
	grade="B"
elif avg>=80 and avg>90:
	grade="C"
elif avg>=70 and avg>80:
	grade="D"
elif avg>=80 and avg>70:
	 grade="E"
else:
	print("Fail")
print(grade)

