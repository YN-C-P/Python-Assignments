print("Program to find factorial of a number")
def fact(a):
    factorial = 1
    for i in range(1, a + 1):
        factorial = factorial * i
    return factorial

no = int(input("Enter a number : "))

result = fact(no)

print(f"The factorial of {no} is : {result}")

