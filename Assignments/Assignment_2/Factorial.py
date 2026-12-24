'''Write a program which accepts one number and prints factorial of that number

    Input:  5
    Output  120
'''
def Factorial(no1):
    product = 1
    for i in range(1, (no1 + 1), 1):
        product = product * i

    return product

def main():
    value = int(input("Enter the number: "))

    result = Factorial(value)
    print("Factorial is:",result)

if(__name__ == "__main__"):
    main()