'''Write a program which accept one number and prints reverse of that number

    Input:  123
    Output: 321
'''

def NumberReverse(no):
    iDigit = 0

    #Updater
    if(no < 0):
        no =  -no
        
    while(no != 0):
        iDigit = no % 10
        print(iDigit,end ="")
        no = no // 10
    

def main():
    value = int(input("Enter the number: "))
    NumberReverse(value)


if(__name__ == "__main__"):
    main()