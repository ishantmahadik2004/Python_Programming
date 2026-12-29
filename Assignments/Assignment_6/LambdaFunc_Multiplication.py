'''Write a function which accepts two numbers and returns multiplication'''

Multiply = lambda no1, no2 : no1 * no2

def main():
    value1 = int(input("Enter 1st number: "))
    value2 = int(input("Enter 2nd number: "))
    
    result = Multiply(value1, value2)
    print("Multiplication is: ",result)

if(__name__ == "__main__"):
    main()