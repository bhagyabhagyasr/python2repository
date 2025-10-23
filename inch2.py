# Program to convert centimeters to inches

len = int(input("Enter a length in centimeters: "))

if len<=0:
    print("Invalid entry")
else:
    inches = len / 2.54
    print(len ,"cm is equal to",inches ,"inch")