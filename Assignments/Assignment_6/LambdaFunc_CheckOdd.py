'''Write a function which accepts one number and returns True if it is Odd and False otherwise'''

ChkOdd = lambda no : ((no % 2) != 0)

def main():
    num = int(input("Enter the number: "))

    result = ChkOdd(num)
    if(result == True):
        print("Number is odd")
    else:
        print("Number is even")

if(__name__ == "__main__"):
    main()