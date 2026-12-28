from functools import reduce
print("Program using lambda and reduce to find the product of numbers in a list")

MULT = lambda x, y: x * y

Data = []
n = int(input("Enter number of elements in list: "))
for i in range(n):
    no = int(input("Enter element: "))
    Data.append(no)

Result = reduce(MULT, Data)
print("Product of the numbers in the list is:", Result)