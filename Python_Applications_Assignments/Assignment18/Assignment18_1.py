def ListSummation(Elements):
    Sum = 0

    for no in Elements:
        Sum = Sum + no

    return Sum

def main():

    Data = list()

    Size = int(input("Enter the Size of list: "))

    print("Enter the elements: ")

    for i in range(Size):
        Elem = int(input())
        Data.append(Elem)

    Summation = ListSummation(Data)
    print("Addition of all elements in list is: ", Summation)

if __name__ == "__main__":
    main()