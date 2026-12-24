'''Write a program which accepts one number and prints cube of that number

    Input:  5
    Output: 125
'''

def Cube(no1):
    ans = no1 ** 3                          #ans = no1 * no1 * no1
    print(f"Cube of {no1} is: {ans}")

def main():
    print("Enter the number:")
    value = int(input())

    Cube(value)

if(__name__ == "__main__"):
    main()