print("Program to find the largest number in a list")

def BigNum():
    
    Data = []

    n = int(input("Enter the count of numbers: "))
    for i in range(1, n + 1):
        no = int(input("Enter a number: "))
        Data.append(no)
    return Data

DATA = BigNum()

result = max(DATA)

print("The largest number in the list is: ",result)




    

    
    
    