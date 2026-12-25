'''Write a program which accepts two number and prints addition, substraction, multiplication, division'''

def Addition(no1, no2):
    result = no1 + no2
    return result

def Substraction(no1, no2):
    result = no1 - no2
    return result

def Multiplication(no1, no2):
    result = no1 * no2
    return result

def Division(no1, no2):
    if(no2 == 0):
        return None
    result = no1 / no2
    return result


def main():
    value1 = int(input("Enter 1st number: "))
    value2 = int(input("Enter 2nd number: "))

    ans = Addition(value1, value2)
    print("Addition is:",ans)

    ans = Substraction(value1, value2)
    print("Substraction is:",ans)

    ans = Multiplication(value1, value2)
    print("Multiplication is:",ans)

    ans = Division(value1, value2)
    print("Division is:",ans)

if(__name__ == "__main__"):
    main()