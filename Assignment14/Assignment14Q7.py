print("Program to check if a number is divisible by 5 using lambda function")

ChkDiv5 = lambda no : no % 5 == 0

no = int(input("Enter a number: "))
if ChkDiv5(no):
    print(True)
else:
    print(False)