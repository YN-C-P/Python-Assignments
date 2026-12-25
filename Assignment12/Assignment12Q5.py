print("Program to count from given number to 1")
def RevNumPrint():
    num = int(input("Enter a number: "))
    for i in range(num, 0, -1):
        print(i)

RevNumPrint()