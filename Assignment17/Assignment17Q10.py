print("Program to find the sum of digits in an integer: ")

def digitsum(n):
    sum = 0
    for i in range(0, len(str(n))):
        sum = sum + int(str(n)[i])

    return sum

no = int(input("Enter a number : "))
result = digitsum(no)

print(f"The number of digits in {no} is : {result}")

             







