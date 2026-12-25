print("Program to find the number of digits in a given number")

def Length():
    S1 = int(input("Enter a number: "))
    return len(str(S1))

length = Length()
print(f"The number of digits is: {length}")