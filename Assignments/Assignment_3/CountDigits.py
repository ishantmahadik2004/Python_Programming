'''Write a program which accept one number and prints counts of digits in that number

    Input:  7521
    Output: 4
'''

def CountDigit(no):
    iCount = 0

    #Updater
    if(no < 0):
        no =  -no
        
    while(no != 0):
        iCount = iCount + 1
        no = no // 10
    return iCount
    

def main():
    value = int(input("Enter the number: "))
    iRet = CountDigit(value)

    print("Number of digits: ",iRet)


if(__name__ == "__main__"):
    main()