from MarvellousNumPrime import *
from functools import reduce
print("Program to find the sum of prime numbers in a list")

def ListPrime():
    
    Data = []

    n = int(input("Enter the count of numbers: "))

    for i in range(1, n + 1):
        no = int(input("Enter a number: "))
        Data.append(no)
    
    PData = []

    for i in range(n):
        if ChkPrime(Data[i]):
            PData.append(Data[i])

    ADD = lambda A,B: A + B

    result = reduce(ADD,PData)
    return result

ans = ListPrime()

print("The sum of prime numbers from the list is: ",ans)
    


    
            








    

    
    
    