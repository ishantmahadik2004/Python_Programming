'''Write a program which accepts one number and prints all odd numbers till that number

    Input:  10
    Output: 2   4   6   8   10
'''

def DisplayOdd(no1):
    for i in range(1, (no1 + 1), 1):
        if((i % 2) == 1):
            print(i, end=" ")

def main():
    value = int(input("Enter the number: "))

    DisplayOdd(value)

if(__name__ == "__main__"):
    main()