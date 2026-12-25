print("Program to assign grade based on marks")

def Grade():
    num = int(input("Enter a number: "))

    if (num > 100) or (num < 0):
        print("Invalid marks")
    else:
        if num >= 75:
            return "Distinction"
        elif num >= 60:
            return "First Class"
        elif num >= 50:
            return "Second Class"
        else:
            return "Fail"

result = Grade()
print(f"Your grade is: {result}")