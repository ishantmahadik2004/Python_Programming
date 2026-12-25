'''Write a program which accept one number and prints that many numbers starting from 1

    Input:  5
    Output: 1   2   3   4   5
'''

def PrintNumbers(no1):
    for x in range(1, no1+1, 1):
        print(x,end=" ")

def main():
    value = int(input("Enter the number: "))
    PrintNumbers(value)

if(__name__ == "__main__"):
    main()