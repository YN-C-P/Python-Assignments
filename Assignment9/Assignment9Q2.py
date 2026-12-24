def CheckGreater():
    no1 = int(input("Enter the first number: "))
    no2 = int(input("Enter the second number: "))

    if no1 > no2:
        print(f"{no1} is greater than {no2}")
    elif no1 < no2:
        print(f"{no2} is greater than {no1}")
    else:
        print(f"{no1} is equal to {no2}")

CheckGreater()
