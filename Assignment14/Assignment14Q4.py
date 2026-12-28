print("Program to find the smaller of two numbers using lambda function")

MIN = lambda A,B: min(A,B)

no1 = int(input("Enter first number: "))
no2 = int(input("Enter second number: "))
result = MIN(no1, no2)
print("Smaller one in", no1, "and", no2, "is", result)