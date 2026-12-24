FilterOdd = lambda No : No % 2 != 0

def main():

    Data = list()

    Size = int(input("Enter the size of the list: "))

    for i in range(Size):
        Element = int(input())
        Data.append(Element)

    OddData = list(filter(FilterOdd, Data))
    print(OddData)

if __name__ == "__main__":
    main()

