print("Program to calculate the area of a circle")

def area():
    Radius = float(input("Enter the radius of the circle: "))
    area = 3.14 * Radius ** 2
    return area

ans = area()

print(f"The area of the circle is: {ans:.2f}")