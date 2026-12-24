'''Write a program which contains a function ChkGreater() that accepts two numbers and prints the greater number

    Input:  10  20
    Output: 20 is greater
'''

def ChkGreater(no1, no2):
    if(no1 > no2):
        print(no1," is greater")
    else:
        print(no2," is greater")

def main():
    value1 = int(input("Enter 1st number: "))
    value2 = int(input("Enter 2nd number: "))

    ChkGreater(value1, value2)

if(__name__ == "__main__"):
    main()