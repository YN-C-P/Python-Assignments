from functools import reduce
print("Program to find the sum of numbers in a list")

def ListSum():
    
    Data = []

    n = int(input("Enter the count of numbers: "))
    for i in range(1, n + 1):
        no = int(input("Enter a number: "))
        Data.append(no)
    return Data

DATA = ListSum()

SUM = lambda A,B : A + B

result = reduce( SUM , DATA)

print("The sum is: ",result)



    

    
    
    