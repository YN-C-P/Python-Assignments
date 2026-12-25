print("Program to check if a number is palindrome or not")

def Palindrome():
    S1 = int(input("Enter a number: "))
    if str(S1) == str(S1)[len(str(S1))-1::-1]:
        return True
    else:
        return False

if Palindrome():
    print("The number is a palindrome.")
else:
    print("The number is not a palindrome.")