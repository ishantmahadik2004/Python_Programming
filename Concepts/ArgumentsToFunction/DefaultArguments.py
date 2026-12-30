def Area(radius, PI):
    result = None
    result = PI * radius * radius
    return result


def main():
    ans = Area(10.5, 3.14)                  #Positional Arguments
    print(ans)

    ans = Area(PI = 3.14, radius = 10.5)    #Keyword Arguments
    print(ans)

if(__name__ == "__main__"):
    main()