print("Program using lambda and filter to find numbers divisible by 5 and 3 in a list")

IsDiv = lambda x: x % 5 == 0 and x % 3 == 0

Data = []
n = int(input("Enter number of elements in list: "))
for i in range(n):
    no = int(input("Enter element: "))
    Data.append(no)

Result = list(filter(IsDiv, Data))
print("Numbers divisible by 5 and 3 in the list are:", Result)