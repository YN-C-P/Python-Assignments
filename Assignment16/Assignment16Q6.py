print("Program to check if a number is positive, negative or zero")
def ChkNum(num):
    if num > 0:
        print("The number is positive.")
    elif num < 0:
        print("The number is negative.")
    else:
        print("The number is zero.")

num = int(input("Enter a number: "))
ChkNum(num)
