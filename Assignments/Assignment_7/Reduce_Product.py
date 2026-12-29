'''Write a lambda function using reduce() which accepts a list of numbers and return product of all elements'''
#import functools

Product = lambda no1, no2 : no1 * no2

def reducex(Task, elements):
    product = 1
    for i in elements:
        product = Task(product, i)

    return product

def main():
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    rdata = reducex(Product, data)

    #Using inbuilt reduce() function
    #rdata = functools.reduce(Product, data)

    print("Product is: ",rdata)

if(__name__ == "__main__"):
    main()