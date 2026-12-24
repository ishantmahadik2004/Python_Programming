'''Write a program which accepts one number and prints square of that number

    Input:  5
    Output: 25
'''

def Square(no1):
    ans = no1 * no1
    print(f"Square of {no1} is: {ans}")

def main():
    print("Enter the number:")
    value = int(input())

    Square(value)

if(__name__ == "__main__"):
    main()