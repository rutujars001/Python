IsDivisible = lambda No: No % 3 == 0 and No % 5 == 0

def main():

    Data = list()

    Size = int(input("Enter the size of list: "))

    print("Enter the elements: ")

    for i in range(Size):
        Element = int(input())
        Data.append(Element)

    FilteredList = list(filter(IsDivisible, Data))

    print("Filtered List is: ", FilteredList)


if __name__ == "__main__":
    main()