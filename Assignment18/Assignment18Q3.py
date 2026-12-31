print("Program to find the smallest number in a list")

def SmallNum():
    
    Data = []

    n = int(input("Enter the count of numbers: "))
    for i in range(1, n + 1):
        no = int(input("Enter a number: "))
        Data.append(no)
    return Data

DATA = SmallNum()

result = min(DATA)

print("The smallest number in the list is: ",result)




    

    
    
    