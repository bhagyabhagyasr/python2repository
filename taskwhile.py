 #Password Validation Write a program that repeatedly asks the user for a password until the correct one (python123) is entered. Use else to print a success message when the loop completes. Solution: password = "" while password != "python123": password = input("Enter password: ") else: print("Correct password!")



'''password=""

while password!="python123":
	password=input("Enter password")
else:
	print("correct password")'''



#   Exercise 2: Find a Number Write a program that searches for a specific number in a list. Use a loop and else to print whether the number was found or not. Solution: numbers = [1, 2, 3, 4, 5] target = 6 for num in numbers: if num == target: print("Number found!") break else: print("Number not found!")


numbers = [1, 2, 3, 4, 5]
target = 6
for num in numbers:
	if num == target:
		print("Number found!")
		break		
	else:
		print("Number not found!")


	