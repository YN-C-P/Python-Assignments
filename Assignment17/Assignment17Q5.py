print("Program to check if a number is prime")

def ChkPrime(a):
    if a>1:    
        for i in range(2,a):
            if(a % i == 0):
                print("The number is not prime")
                break
        else:
            print("The number is prime")
    else:
        print("The number is not prime")
    


no = int(input("Enter a number : "))

ChkPrime(no)



