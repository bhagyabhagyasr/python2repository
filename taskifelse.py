#  Create a program that asks for a student’s score and then assigns a grade based on their score using if, elif, and else. If their score is above 95, also congratulate them with a ‘High Distinction’ message." Another Exercise: "Write a program to check if a number is positive, negative, or zero, using an if-elif-else structure.



'''mark=int(input("Enter mark :"))

if mark>=95:
	print("congragulations ,High distinction")
elif mark>=85:
	print("A grade")
elif mark>=75:
	print("B grade")
elif mark>=65:
	print("C grade")
elif mark>=55:
	print("D grade")
else:
	print("Fail")'''



num=int(input("Enter number:"))

if num>0:
	print("positive number")
elif num<0:
	print("negative number")
else:
	print("zero") 