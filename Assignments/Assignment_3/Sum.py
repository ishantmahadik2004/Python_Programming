'''Write a program which accept one number and prints sum of digits

    Input:  123
    Output: 6
'''

def Sum(no):
    iSum = 0
    iDigit = 0

    #Updater
    if(no < 0):
        no =  -no
        
    while(no != 0):
        iDigit = no % 10
        iSum = iSum + iDigit
        no = no // 10
    return iSum
    

def main():
    value = int(input("Enter the number: "))
    iRet = Sum(value)

    print("Sum of digits: ",iRet)


if(__name__ == "__main__"):
    main()