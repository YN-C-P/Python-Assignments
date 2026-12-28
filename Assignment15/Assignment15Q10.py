from functools import reduce
print("Program using lambda and filter to count even numbers in a list")

IsEven = lambda x: x % 2 == 0

Data = []
n = int(input("Enter number of elements in list: "))
for i in range(n):
    no = int(input("Enter element: "))
    Data.append(no)

Result = len(list(filter(IsEven, Data)))
print("Count of even numbers in the list is:", Result)