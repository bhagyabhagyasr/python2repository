#Keep asking the user for a number until they enter a negative number.

num = int(input("Enter a number: "))

while num >= 0:
    print("You entered positive number")
    num = int(input("Enter another number: "))

print("Negative number entered. Loop stopped.")