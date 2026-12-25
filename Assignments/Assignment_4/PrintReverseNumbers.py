'''Write a program which accept one number and prints that many numbers starting from 1

    Input:  5
    Output: 5   4   3   2   1
'''

def PrintNumbers(no1):
    for x in range(no1, 0, -1):
        print(x,end=" ")

def main():
    value = int(input("Enter the number: "))
    PrintNumbers(value)

if(__name__ == "__main__"):
    main()