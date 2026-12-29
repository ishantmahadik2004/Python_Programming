'''Write a lambda function using map() function which accepts a list of numbers and return list of squares of each number'''

Square = lambda no : no ** 2

def mapx(Task, elements):
    result = []
    for i in elements:
        ans = Task(i)
        result.append(ans)
    return result


def main():
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    mdata = list(mapx(Square, data))

    #Using inbuilt map() function
    #mdata = list(map(Square, data))

    print(mdata)

if(__name__ == "__main__"):
    main()