import MarvellousList

def main():

    Data = []

    Size = int(input("Enter number of elements: "))
    print("Please Enter the elements: ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Answer = MarvellousList.Summation(Data)
    print("Summation is: ", Answer)

if __name__ == "__main__":
    main()