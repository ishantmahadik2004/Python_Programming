'''Write a function which accepts one number and returns True if it is Even and False otherwise'''

ChkEven = lambda no : ((no % 2) == 0)

def main():
    num = int(input("Enter the number: "))

    result = ChkEven(num)
    if(result == True):
        print("Number is even")
    else:
        print("Number is odd")

if(__name__ == "__main__"):
    main()