print("Program to check if a number is a perfect number")

def chkPerfect():
    sum_div = 0
    num = int(input("Enter a number: "))
    for i in range(1, num):
        if num % i == 0:
            sum_div = sum_div + i
    return sum_div == num

if chkPerfect():
    print("The number is a perfect number.")

else:
    print("The number is not a perfect number.")
