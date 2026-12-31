print("Program to check if a number is even or odd")
def ChkEven(no):
    if no % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")
    
num = int(input("Enter a number: "))

ChkEven(num)

