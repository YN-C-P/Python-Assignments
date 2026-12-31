print("Program to find the frequency of number in a list")

def FreqCount():
    
    Data = []

    n = int(input("Enter the count of numbers: "))

    for i in range(1, n + 1):
        no = int(input("Enter a number: "))
        Data.append(no)
    
    a = int(input("Enter the number whose frequency you want to find: "))
    b = 0
    for i in range(n):
        if a == Data[i]:
            b = b + 1
            


    print(f"The frequency of {a} in list is: {b} ")
FreqCount()




    

    
    
    