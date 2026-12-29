def GreatestAmongList(Elements):
    Greater = 0

    for no in Elements:
        if no > Greater:
            Greater = no

    return Greater

def main():

    Data = list()

    Size = int(input("Enter the size of list: "))

    print("Enter the elements: ")

    for i in range(Size):
        Elem = int(input())
        Data.append(Elem)

    GreatestElement = GreatestAmongList(Data)

    print("The Greatest Element of List is: ", GreatestElement)

if __name__ == "__main__":
    main()