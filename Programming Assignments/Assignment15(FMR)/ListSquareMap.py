Square = lambda No: No * No

def main():

    Data = list()

    Size = int(input("Enter the size of the list"))

    print("Enter the elements")

    for i in range(Size):
        Element = int(input())
        Data.append(Element)

    MappedData = list(map(Square, Data))

    print(MappedData)


if __name__ == "__main__":
    main()