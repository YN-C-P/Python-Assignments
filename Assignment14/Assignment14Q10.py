print("Program to find the Largest of three numbers using lambda function")

MAX = lambda A,B,C: max(A,B,C)

no1 = int(input("Enter first number: "))
no2 = int(input("Enter second number: "))
no3 = int(input("Enter third number: "))
result = MAX(no1, no2, no3)
print("Largest one among", no1, ",", no2, "and", no3, "is", result)