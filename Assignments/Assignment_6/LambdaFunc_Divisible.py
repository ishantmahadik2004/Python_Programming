'''Write a function which accepts one number and returns True if it is divisible by 5 and False otherwise'''

ChkDivisibility = lambda no : ((no % 5) == 0)

def main():
    num = int(input("Enter the number: "))

    result = ChkDivisibility(num)
    
    if(result == True):
        print("Number is Divisible by 5")
    else:
        print("Number is not divisible by 5")

if(__name__ == "__main__"):
    main()