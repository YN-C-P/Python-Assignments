print("Program to check if a number is odd using lambda function")

ChkOdd = lambda no : no % 2 != 0

no = int(input("Enter a number: "))
if ChkOdd(no):
    print(True)
else:
    print(False)