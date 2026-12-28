from functools import reduce
print("Program using lambda and reduce to find the Smallest number in a list")

MIN = lambda x, y: x if x < y else y

Data = []
n = int(input("Enter number of elements in list: "))
for i in range(n):
    no = int(input("Enter element: "))
    Data.append(no)

Result = reduce(MIN, Data)
print("Smallest number in the list is:", Result)