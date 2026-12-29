'''Write a function which accepts three numbers and returns largest number'''

Largest = lambda no1, no2, no3 : (no1 if no1 > no3 else no3) if no1 > no2 else (no2 if no2 > no3 else no3)

def main():
    value1 = int(input("Enter 1st number: "))
    value2 = int(input("Enter 2nd number: "))
    value3 = int(input("Enter 3rd number: "))

    result = Largest(value1, value2, value3)
    print("Largest number is: ",result)

if(__name__ == "__main__"):
    main()