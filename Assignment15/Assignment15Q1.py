print("Program using lambda and map to find the square of numbers in a list")

Sqr = lambda x: x ** 2

Data = []
n = int(input("Enter number of elements in list: "))
for i in range(n):
    no = int(input("Enter element: "))
    Data.append(no)

Result = list(map(Sqr, Data))
print("Squares of the numbers in the list are:", Result)