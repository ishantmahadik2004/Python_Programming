'''Write a program which accept one number and checks whether it is prime or not

    Input:  11
    Output: Prime Number
'''

def CheckPrime(no):
    bFlag = True
    for i in range(2, int(no / 2), 1):
        if((i % 2) == 0):
            bFalg = False
            break
    return bFlag

def main():
    value = int(input("Enter the number: "))
    bRet = CheckPrime(value)

    if(bRet == True):
        print("Prime Number")
    else:
        print("Number is not prime")


if(__name__ == "__main__"):
    main()