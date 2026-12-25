print("Program to calculate sum, difference, product and quotient of two numbers")
def Operation():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    
    add = num1 + num2
    sub = num1 - num2
    mul = num1 * num2
    div = num1 / num2


    return add, sub, mul, div

OPP = Operation()

print("The sum is:",OPP[0])
print("The difference is:",OPP[1])
print("The product is:",OPP[2])
print("The quotient is:",OPP[3])