
def pattern(a):
    for row in range(a):
        for i in range(a):
            print("*", end=" ")
        print()

no = int(input("Enter the number of rows for the pattern: "))
pattern(no)
