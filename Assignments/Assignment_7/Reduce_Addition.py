'''Write a lambda function using reduce() which accepts a list of numbers and return addition of all elements'''
#import functools

Add = lambda no1, no2 : no1 + no2

def reducex(Task, elements):
    sum = 0
    for i in elements:
        sum = Task(sum, i)

    return sum

def main():
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    rdata = reducex(Add, data)

    #Using inbuilt reduce() function
    #rdata = functools.reduce(Add, data)

    print("Addition is: ",rdata)

if(__name__ == "__main__"):
    main()