from functools import reduce
print("Program using lambda and reduce to find the Largest number in a list")

MAX = lambda x, y: x if x > y else y

Data = []
n = int(input("Enter number of elements in list: "))
for i in range(n):
    no = int(input("Enter element: "))
    Data.append(no)

Result = reduce(MAX, Data)
print("Largest number in the list is:", Result)