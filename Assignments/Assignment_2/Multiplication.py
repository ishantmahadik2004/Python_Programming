'''Write a program which accepts one number and prints multiplication table of that number

    Input:  4
    Output: 4   8   12  16  20  24  28  32  36  40
'''

def Multiplication(no1):
    for i in range(1, 11, 1):
        print(f"{no1 * i}")

def main():
    value1 = int(input("Enter the number: "))
    Multiplication(value1)

if(__name__ == "__main__"):
    main()