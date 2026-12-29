def CheckFrequency(Elements, Search):

    Count = 0

    for no in Elements:
        if no == Search:
            Count = Count + 1

    return Count

def main():

    Data = list()

    Size = int(input("Enter the size of list: "))
    print("Enter the elements: ")

    for i in range(Size):
        Elem = int(input())
        Data.append(Elem)

    Search = int(input("Enter an element to calculate the frequency of: "))

    Frequency = CheckFrequency(Data, Search)

    print("The frequency of given search element is: ", Frequency)
        

if __name__ == "__main__":
    main()