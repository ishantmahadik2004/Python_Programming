'''Write a program which accepts one number and prints factors of that number

    Input:  12
    Output  1   2   3   4   6   12
'''
def Factors(no):
    
    for i in range(1, (no // 2) + 1, 1):
        if((no % i) == 0):
            print(i,end=" ")
    print(no)

def main():
    value = int(input("Enter the number: "))

    Factors(value)

if(__name__ == "__main__"):
    main()