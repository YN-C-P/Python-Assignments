def Divisible():
    no1 = int(input("Enter the number: "))

    if (no1 % 5 == 0 and no1 % 3 == 0):
        print(f"{no1} is divisible by both 5 and 3")
    else:
        print(f"{no1} is not divisible by both 5 and 3")

Divisible()