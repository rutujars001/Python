from functools import reduce

Minimum = lambda No1, No2: No1 if No1 < No2 else No2

def main():

    Data = list()

    Size = int(input("Enter the size of the list: "))

    print("Enter the elements: ")

    for i in range(Size):
        Element = int(input())
        Data.append(Element)

    MinimumElement = reduce(Minimum, Data)

    print("The minimum element is: ", MinimumElement)

if __name__ == "__main__":
    main()

