print("Program to check if a number is even using lambda function")

ChkEven = lambda no : no % 2 == 0

no = int(input("Enter a number: "))
if ChkEven(no):
    print(True)
else:
    print(False)