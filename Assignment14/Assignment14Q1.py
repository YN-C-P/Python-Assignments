print("Program to find the square of a number using lambda function")

Sqr = lambda x: x ** 2

no = int(input("Enter a number: "))
result = Sqr(no)
print("Square of", no, "is", result)