'''Write a function which accepts two numbers and returns minimum of that numbers'''

Minimum = lambda x, y : x if x < y else y

def main():
    result = Minimum(10, 25)
    print("Minimum is: ",result)

if(__name__ == "__main__"):
    main()