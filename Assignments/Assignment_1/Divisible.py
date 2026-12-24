'''Write a program which accepts one number and check whether it is divisible by 3 and 5

    Input:  15
    Output: Divisible by 3 and 5
'''

def Divisible(no1):
    if(((no1 % 3) == 0) and ((no1 % 5) == 0)):
        return True
    else:
        return False

def main():
    value = int(input("Enter the number: "))

    result = Divisible(value)
    if(result == True):
        print("Divisible by 3 and 5")
    else:
        print("Not divisible")

if(__name__ == "__main__"):
    main()