'''Write a function which accepts two numbers and returns maximum of that numbers'''

Maximum = lambda x, y : x if x > y else y

def main():
    result = Maximum(10, 25)
    print("Maximum is: ",result)

if(__name__ == "__main__"):
    main()