IsEven = lambda No: No % 2 == 0

def main():

    Data = list()

    Size = int(input("Enter the size of the list: "))

    print("Enter the elements: ")

    for i in range(Size):
        Element = int(input())
        Data.append(Element)

    EvenList = list(filter(IsEven, Data))
    print("The Number of even elements in the given list is: ", len(EvenList))

if __name__ == "__main__":
    main()