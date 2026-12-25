print("Program to calculate the area of a rectangle")

def area():
    length = float(input("Enter the length of the rectangle: "))
    breadth = float(input("Enter the breadth of the rectangle: "))
    area = length * breadth
    return area

ans = area()

print(f"The area of the rectangle is: {ans:.2f}")