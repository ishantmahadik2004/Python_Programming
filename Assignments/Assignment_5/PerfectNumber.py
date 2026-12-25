'''Write a program which accept one number and check whether it is perfect number or not

    Input:  6
    Output: Perfect Number
'''
def CheckPerfect(no):
    sum = 0
    for i in range(1, (no // 2) + 1, 1):
        if(no % i == 0):
            sum = sum + i

    if(sum == no):
        return True
    else:
        return False

def main():
    value = int(input("Enter the number: "))

    ans = CheckPerfect(value)
    if(ans == True):
        print("Perfect Number")
    else:
        print("Number is not perfect")

if(__name__ == "__main__"):
    main()