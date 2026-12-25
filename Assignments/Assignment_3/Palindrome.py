'''Write a program which accept one number and check whether it is palindrome or not

    Input:  121
    Output: Palindrome
'''

def Palindrome(no):
    iDigit = 0
    rev = 0
    temp = no

    #Updater
    if(no < 0):
        no =  -no
        
    while(no != 0):
        iDigit = no % 10
        rev = (rev * 10) + iDigit
        no = no // 10

    if(temp == rev):
        return True
    else:
        return False

def main():
    value = int(input("Enter the number: "))
    bRet = Palindrome(value)

    if(bRet == True):
        print("Palindrome")
    else:
        print("Not Palindrome")


if(__name__ == "__main__"):
    main()