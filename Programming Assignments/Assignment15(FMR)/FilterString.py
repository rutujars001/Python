Filteration = lambda Word: len(Word) > 5

def main():

    Data = list()

    Size = int(input("Enter the size of list: "))

    print("Enter the Strings: ")

    for i in range(Size):
        Word = input()
        Data.append(Word)

    FilteredList = list(filter(Filteration, Data))
    print("The filtered list is: ", FilteredList)

if __name__ == "__main__":
    main()