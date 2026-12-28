print("Program to find the cube of a number using lambda function")

Cube = lambda x: x ** 3

no = int(input("Enter a number: "))
result = Cube(no)
print("Cube of", no, "is", result)