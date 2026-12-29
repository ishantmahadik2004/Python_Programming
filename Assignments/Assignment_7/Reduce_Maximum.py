'''Write a lambda function using reduce() which accepts a list of numbers and return maximum element'''
#import functools

Maximum = lambda no1, no2 : no1 if no1 > no2 else no2

def reducex(Task, elements):
    max = elements[0]
    for i in elements:
        max = Task(max, i)

    return max

def main():
    data = [1, 2, 3, 4, 5, 66, 7, 8, 9]

    rdata = reducex(Maximum, data)

    #Using inbuilt reduce() function
    #rdata = functools.reduce(Maximum, data)

    print("Maximum is: ",rdata)

if(__name__ == "__main__"):
    main()