print("Program to reverse a given number")

def reverse_number():
    S1 = int(input("Enter a number: "))
    return str(S1)[len(str(S1))-1::-1]

num = reverse_number()
print(f"The reversed number is: {num}")