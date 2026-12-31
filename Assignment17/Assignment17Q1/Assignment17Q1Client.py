from Arithematic17Q1 import *

print("Program to perform arithmetic operations.")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

option = input("Enter the operation you want to perform (+, -, *, /): ")

if option == '+':
    result = ADD(num1, num2)
    print(f"The result of addition is: {result}")

elif option == '-':
    result = SUB(num1, num2)
    print(f"The result of subtraction is: {result}")

elif option == '*':
    result = MULT(num1, num2)
    print(f"The result of multiplication is: {result}")

elif option == '/':
    if num2 != 0:
        result = DIV(num1, num2)
        print(f"The result of division is: {result}")
        
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation selected.")