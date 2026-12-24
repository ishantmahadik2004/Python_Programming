'''Write a program which accept one number and prints sum of first N natural numbers

    Input:  5
    Output: 15
'''

def SumOfNaturalNumbers(no1):
    sum = 0
    for x in range(1, no1+1, 1):
        sum = sum + x

    return sum

def main():
    value = int(input("Enter the number: "))
    result = SumOfNaturalNumbers(value)
    print("Sum is:",result)

if(__name__ == "__main__"):
    main()