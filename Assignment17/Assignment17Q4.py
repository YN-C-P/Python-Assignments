print("Program to find sum of factors of a number")

def FactSum(a):
    sum = 0
    for i in range(1,a + 1):
        if(a % i == 0):
            sum = sum + i
    return sum


no = int(input("Enter a number : "))

result = FactSum(no)

print(f"The sum of factors of {no} is : {result}")

