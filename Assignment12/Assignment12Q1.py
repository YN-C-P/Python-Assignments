print("Program to check if a character is a vowel or consonant")
CHAR = input("Enter a character: ")

if CHAR.isalpha():
    if CHAR.lower() in ['a', 'e', 'i', 'o', 'u']:
        print(f"{CHAR} is a vowel.")
    else:
        print(f"{CHAR} is a consonant.")
else:
    print(f"{CHAR} is not an alphabetic character.")