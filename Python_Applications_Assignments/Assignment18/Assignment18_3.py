def MinimumAmongList(Elements):

    Minimum = Elements[0]

    for i in range(1, len(Elements)):
        if Elements[i] < Minimum:
            Minimum = Elements[i]

    return Minimum

def main():

    Data = list()

    Size = int(input("Enter the size of elements: "))

    print("Enter the elements: ")

    for i in range(Size):
        Elem = int(input())
        Data.append(Elem)

    MinimumElement = MinimumAmongList(Data)

    print("The Minimum Element Among the list is: ", MinimumElement)

if __name__ == "__main__":
    main()