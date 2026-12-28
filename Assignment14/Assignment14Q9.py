print("Program to Multiply two numbers using lambda function")

MULT = lambda A,B: A * B

no1 = int(input("Enter first number: "))
no2 = int(input("Enter second number: "))
result = MULT(no1, no2)
print("Product of", no1, "and", no2, "is", result)