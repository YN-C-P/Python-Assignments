print("Program to convert number to binary")

def Binary():
    num = int(input("Enter a number: "))
    binary = bin(num).replace("0b", "")
    return binary

ans = Binary()
print(f"The binary representation of the number is: {ans}")