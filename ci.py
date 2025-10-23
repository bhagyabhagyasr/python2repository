# calculate compound interest



p=int(input("Enter the principle amount"))

n=int(input("Enter the no of year"))

r=int(input("Enter rate of interest"))

ci=p*(1+r/100)**n

print("Compound interest =",ci)
