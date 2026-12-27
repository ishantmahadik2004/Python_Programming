def Addition(no1, no2):
    result = 0
    result = no1 + no2
    return result

def Substraction(no1, no2):
    result = 0
    result = no1 - no2
    return result

def main():
    value1 = int(input("Enter 1st number: "))
    value2 = int(input("Enter 2nd number: "))

    ans = Addition(value1, value2)
    print("Addition is:",ans)

    ans = Substraction(value1, value2)
    print("Substraction is:",ans)

if(__name__ == "__main__"):
    main()

