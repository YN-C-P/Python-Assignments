print("Program to find the Larger of two numbers using lambda function")

MAX = lambda A,B: max(A,B)

no1 = int(input("Enter first number: "))
no2 = int(input("Enter second number: "))
result = MAX(no1, no2)
print("Larger one in", no1, "and", no2, "is", result)