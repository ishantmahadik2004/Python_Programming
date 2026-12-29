'''Write a lambda function using filter() function which accepts a list of numbers and return count of even numbers'''

ChkEvenCount = lambda no : no % 2 == 0

def filterx(Task, elements):
    count = 0
    for i in elements:
        ans = Task(i)
        if(ans == True):
            count = count + 1
    return count


def main():
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    mdata = filterx(ChkEvenCount, data)

    #Using inbuilt filter() Function
    #mdata = len(list(filter(ChkEvenCount, data)))

    print(mdata)

if(__name__ == "__main__"):
    main()