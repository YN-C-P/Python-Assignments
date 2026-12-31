print("Program to display an inverted right angled triangle with [n] height and length")

def triangle(n):
    for i in range(n, 0, -1):
        for j in range(i):
            print("*", end=" ")
        print()
no = int(input("Enter the height of the triangle: "))
triangle(no)

             







