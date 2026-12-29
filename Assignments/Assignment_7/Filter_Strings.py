'''Write a lambda function using filter() function which accepts a list of strings and return list of strings having length greater than 5'''

Str_Length = lambda str : len(str) > 5

def filterx(Task, elements):
    result = []
    for i in elements:
        ans = Task(i)
        if(ans == True):
            result.append(i)
    return result


def main():
    data = ["Jay", "Ganesh", "Ishant", "Hello", "Marvellous"]

    mdata = list(filterx(Str_Length, data))

    #Using inbuilt filter() Function
    #mdata = list(filter(Str_Length, data))

    print(mdata)

if(__name__ == "__main__"):
    main()