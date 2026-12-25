'''Write a program which acepts length and width of circle and prints area'''

from math import pi
def Area(radius):
    result = pi * radius * radius

    return result

def main():
    radius = int(input("Enter radius: "))

    ans = Area(radius)
    print("Area is:",ans)

if(__name__ == "__main__"):
    main()