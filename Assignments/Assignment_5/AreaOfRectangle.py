'''Write a program which acepts length and width of rectangle and prints area'''

def Area(length, breadth):
    result = length * breadth

    return result

def main():
    length = int(input("Enter length: "))
    breadth = int(input("Enter breadth: "))

    ans = Area(length, breadth)
    print("Area is:",ans)


if(__name__ == "__main__"):
    main()