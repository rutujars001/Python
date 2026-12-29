import MarvellousNum

def ListPrime(Elements):

    Sum = 0

    for no in Elements:
        Sum = Sum + no

    return Sum

def main():

    Data = list()

    Size = int(input("Enter the size of the list: "))
    print("Enter the elements: ")

    for i in range(Size):
        Elem = int(input())
        Data.append(Elem)

    PrimeList = list()

    for no in Data:
        if MarvellousNum.ChkPrime(no):
            PrimeList.append(no)

    # print(PrimeList)

    PrimeSummation = ListPrime(PrimeList)

    print("The Addition of all the prime elements in list is: ", PrimeSummation)

if __name__ == "__main__":
    main()