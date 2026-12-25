'''Write a program which accepts one number as input and prints binary equivalent'''

def DecToBinary(no):
    if (no == 0):
        print("Binary equivalent: 0")
        return

    temp = no
    remainder = 0
    binary = ""

    while(temp > 0):
        remainder = temp % 2
        binary = str(remainder) + binary
        temp = temp // 2
    print("Binary equivalent:",binary)

def main():
    value = int(input("Enter the number: "))
    DecToBinary(value)

if(__name__ == "__main__"):
    main()