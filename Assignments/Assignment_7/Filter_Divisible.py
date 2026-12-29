'''Write a lambda function using filter() function which accepts a list of numbers and return list of numbers divisible by both 3 and 5'''

Divisible = lambda no : no % 3 == 0 and no % 5 == 0

def filterx(Task, elements):
    result = []
    for i in elements:
        ans = Task(i)
        if(ans == True):
            result.append(i)
    return result


def main():
    data = [11, 20, 15, 16, 25, 41, 30]

    mdata = list(filterx(Divisible, data))

    #Using inbuilt filter() Function
    #mdata = list(filter(Divisible, data))

    print(mdata)

if(__name__ == "__main__"):
    main()