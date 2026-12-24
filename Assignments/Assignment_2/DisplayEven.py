'''Write a program which accepts one number and prints all even numbers till that number

    Input:  10
    Output: 2   4   6   8   10
'''

def DisplayEven(no1):
    for i in range(1, (no1 + 1), 1):
        if((i % 2) == 0):
            print(i, end=" ")

def main():
    value = int(input("Enter the number: "))

    DisplayEven(value)

if(__name__ == "__main__"):
    main()