#check whether a person voting eligible or not

age=int(input("enter age"))

data="ineligible"

if age>18:
	data="eligible"
print(data)
	