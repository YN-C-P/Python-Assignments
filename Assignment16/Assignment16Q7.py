print("Program to check if a number is divisible by 5")

def DIV5(no):
    if no % 5 == 0:
        return True
    else:
        return False

num = int(input("Enter a number: "))
result = DIV5(num)

if result:
    print("The number is divisible by 5.")
else:
    print("The number is not divisible by 5.")
