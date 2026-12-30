def Display(*no):
    print(no)
    print(type(no))
    print(len(no))

def main():
    Display(11, 90.78, "Pune", True)

if(__name__ == "__main__"):
    main()