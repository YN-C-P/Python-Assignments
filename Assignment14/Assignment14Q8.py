print("Program to Add two numbers using lambda function")

ADD = lambda A,B: A + B

no1 = int(input("Enter first number: "))
no2 = int(input("Enter second number: "))
result = ADD(no1, no2)
print("Sum of", no1, "and", no2, "is", result)