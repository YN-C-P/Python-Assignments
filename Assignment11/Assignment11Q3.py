print("Program to find the sum of digits of a given number")

def Length_Sum():
    S1 = int(input("Enter a number: "))
    
    sum = 0
    for i in range(0, len(str(S1))):
        sum = sum + int(str(S1)[i])
    return sum

length = Length_Sum()
print(f"The sum of digits is: {length}")