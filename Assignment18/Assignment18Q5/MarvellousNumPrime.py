def ChkPrime(a):
    if a>1:    
        for i in range(2,a):
            if(a % i == 0):
                return False
                break
        else:
            return True
    else:
        return False
    
