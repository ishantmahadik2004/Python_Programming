def Area(PI = 3.14, radius):        #Error
    result = None
    result = PI * radius * radius
    return result


def main():
    ans = Area(10.5)                        
    print("Area is:",ans)

    ans = Area(10.5, 7.5)                   
    print("Area is:",ans)

    ans = Area(PI = 7.5, radius = 10.5)     
    print("Area is:",ans)

if(__name__ == "__main__"):
    main()