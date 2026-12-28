print("Program using lambda and filter to find the even numbers in a list")

IsEven = lambda x: x % 2 == 0

Data = []
n = int(input("Enter number of elements in list: "))
for i in range(n):
    no = int(input("Enter element: "))
    Data.append(no)

Result = list(filter(IsEven, Data))
print("Even numbers in the list are:", Result)