FilterEven = lambda No : No % 2 == 0

def main():

    Data = list()

    Size = int(input("Enter the size of the list: "))

    print("Enter the elements:")

    for i in range(Size):
        Element = int(input())
        Data.append(Element)

    EvenData = list(filter(FilterEven, Data))
    print(EvenData)

if __name__ == "__main__":
    main()

