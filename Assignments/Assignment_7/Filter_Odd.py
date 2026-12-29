'''Write a lambda function using filter() function which accepts a list of numbers and return list of odd numbers'''

ChkOdd = lambda no : no % 2 != 0

def filterx(Task, elements):
    result = []
    for i in elements:
        ans = Task(i)
        if(ans == True):
            result.append(i)
    return result


def main():
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    mdata = list(filterx(ChkOdd, data))

    #Using inbuilt filter() Function
    #mdata = list(filter(ChkOdd, data))

    print(mdata)

if(__name__ == "__main__"):
    main()