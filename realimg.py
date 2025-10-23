# Program to check if roots of a quadratic equation are real or imaginary

a = int(input("Enter coefficient a: "))
b = int(input("Enter coefficient b: "))
c = int(input("Enter coefficient c: "))

discriminant = b**2 - 4*a*c

if discriminant > 0:
    print("The roots are real and distinct.")
elif discriminant == 0:
    print("The roots are real and equal.")
else:
    print("The roots are imaginary.")

