print("Program to display pattern [example]: ")
print("1 2 3 4 5")
print("1 2 3 4 5")
print("1 2 3 4 5")
print("1 2 3 4 5")
print("1 2 3 4 5")
def pattern(n):
    for i in range(1, n + 1):
        for j in range(1 , n + 1):
            print(j, end=" ")
        print()
no = int(input("Enter a number : "))
pattern(no)

             







