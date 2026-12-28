from functools import reduce
print("Program using lambda and filter to return strings with length greater than 5 in a list")

LEN5 = lambda s: len(s) > 5

Data = []
n = int(input("Enter number of elements in list: "))
for i in range(n):
    s = input("Enter string: ")
    Data.append(s)

Result = list(filter(LEN5, Data))
print("Strings with length greater than 5 in the list are:", Result)